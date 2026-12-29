import type { Message } from "./api";

export function Chat({ messages }: { messages: Message[] }) {
  return (
    <ol className="chat" aria-label="Messages" aria-live="polite">
      {messages.map((message) => (
        <li key={message.id} className={message.is_system ? "bubble" : "bubble mine"} dir="auto">
          {message.message}
        </li>
      ))}
    </ol>
  );
}
