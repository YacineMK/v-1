import { Button, Spinner } from "glisse";
import { useEffect, useRef } from "react";
import type { Message } from "./api";
import { reload } from "./icons";

interface Props {
  messages: Message[];
  onRetry: (text: string) => void;
}

export function Chat({ messages, onRetry }: Props) {
  const active = messages.filter(({ status }) => status === "pending" || status === "in_progress");
  const status = active[0]?.status;
  const last = messages.findLast((message) => !message.is_system);
  const failed = last?.status === "failed" ? last : null;

  const end = useRef<HTMLLIElement>(null);
  useEffect(() => end.current?.scrollIntoView({ block: "nearest" }), [messages.length, status]);

  return (
    <ol className="flex flex-1 flex-col gap-2.5 overflow-y-auto p-1" aria-label="Messages" aria-live="polite">
      {messages.map((message) => (
        <li
          key={message.id}
          className={`max-w-[85%] rounded-2xl px-3.5 py-2.5 wrap-anywhere whitespace-pre-wrap ${message.is_system ? "self-start bg-white/90" : "self-end bg-(--lg-fill) text-white"}`}
          dir="auto"
        >
          {message.message.split(/(https?:\/\/\S+)/).map((part, index) =>
            index % 2 ? (
              <a key={index} href={part} target="_blank" rel="noreferrer" className="underline">
                {part}
              </a>
            ) : (
              part
            ),
          )}
        </li>
      ))}
      {failed && !status && (
        <li>
          <Button size="sm" icon={reload} onClick={() => onRetry(failed.message)}>
            Try again
          </Button>
        </li>
      )}
      {status && (
        <li className="flex items-center gap-2 self-start rounded-2xl bg-white/90 px-3.5 py-1.5">
          <Spinner size="sm" />
          {status === "pending" ? "Waiting for the agents" : "The agents are working"}
        </li>
      )}
      <li ref={end} aria-hidden="true" />
    </ol>
  );
}
