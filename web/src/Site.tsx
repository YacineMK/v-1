import { useCallback, useEffect, useState } from "react";
import { api, type Channel, type Message } from "./api";
import { Chat } from "./Chat";

export function Site({ channel, onError }: { channel: Channel; onError: (error: Error) => void }) {
  const [messages, setMessages] = useState<Message[]>([]);

  const load = useCallback(() => api.messages(channel.id).then(setMessages).catch(onError), [channel.id, onError]);

  useEffect(() => {
    load();
  }, [load]);

  return (
    <section className="talk">
      <Chat messages={messages} />
    </section>
  );
}
