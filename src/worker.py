import logging
import time

from sqlalchemy import select, update
from sqlalchemy.orm import Session

import workflow
from infra.db.models import Chat, Message
from infra.db.postgres import SessionLocal

HISTORY = 20

logger = logging.getLogger("worker")


def claim(session: Session) -> Message | None:
    """Take the oldest waiting message."""
    message = session.scalars(
        select(Message)
        .join(Chat)
        .where(Message.status == "pending", Chat.deleted_at.is_(None))
        .order_by(Message.id)
        .limit(1)
        .with_for_update(of=Message, skip_locked=True)
    ).first()
    if message:
        message.status = "in_progress"
    session.commit()
    return message


def conversation(session: Session, message: Message) -> str:
    """The recent chat of a channel, ending with the given message."""
    history = session.scalars(
        select(Message)
        .where(Message.channel_id == message.channel_id, Message.status != "pending", Message.id != message.id)
        .order_by(Message.id.desc())
        .limit(HISTORY)
    ).all()
    return "\n\n".join(
        f"{'assistant' if m.is_system else 'user'}: {m.message}" for m in [*reversed(history), message]
    )


def process(session: Session, message: Message) -> None:
    logger.info("Message %s: started", message.id)
    try:
        chat = session.get(Chat, message.channel_id)
        status, reply = workflow.run(session, chat, conversation(session, message))
    except Exception:
        logger.exception("Message %s: failed", message.id)
        session.rollback()
        status, reply = "failed", "Something went wrong during the build. Please send your request again."
    message.status = status
    session.add(Message(channel_id=message.channel_id, message=reply, is_system=True, status="completed"))
    session.commit()
    logger.info("Message %s: %s", message.id, status)


def fail_interrupted(session: Session) -> None:
    """Close the builds that a crash or restart cut short."""
    # shortcut: assumes a single worker, add a heartbeat column before running several.
    session.execute(update(Message).where(Message.status == "in_progress").values(status="failed"))
    session.commit()


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    with SessionLocal() as session:
        fail_interrupted(session)
    logger.info("Waiting for messages")
    while True:
        with SessionLocal() as session:
            message = claim(session)
            if message:
                process(session, message)
        if not message:
            time.sleep(2)


if __name__ == "__main__":
    main()
