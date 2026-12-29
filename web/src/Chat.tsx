import { Spinner } from "glisse";
import { useEffect, useRef } from "react";
import type { Message } from "./api";

export function Chat({ messages }: { messages: Message[] }) {
  const active = messages.filter(({ status }) => status === "pending" || status === "in_progress");
  const status = active[0]?.status;

  const end = useRef<HTMLLIElement>(null);
  useEffect(() => end.current?.scrollIntoView({ block: "nearest" }), [messages.length, status]);

  return (
    <ol className="chat" aria-label="Messages" aria-live="polite">
      {messages.map((message) => (
        <li key={message.id} className={message.is_system ? "bubble" : "bubble mine"} dir="auto">
          {message.message.split(/(https?:\/\/\S+)/).map((part, index) =>
            index % 2 ? (
              <a key={index} href={part} target="_blank" rel="noreferrer">
                {part}
              </a>
            ) : (
              part
            ),
          )}
        </li>
      ))}
      {status && (
        <li className="status">
          <Spinner size="sm" />
          {status === "pending" ? "Waiting for the agents" : "The agents are working"}
        </li>
      )}
      <li ref={end} aria-hidden="true" />
    </ol>
  );
}
