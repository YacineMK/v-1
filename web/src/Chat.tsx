import type { Message } from "./api";

export function Chat({ messages }: { messages: Message[] }) {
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
    </ol>
  );
}
