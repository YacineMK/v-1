import { SegmentedControl } from "glisse";
import { useCallback, useEffect, useState } from "react";
import { api, type Channel, type Message } from "./api";
import { Chat } from "./Chat";
import { Composer } from "./Composer";
import { LivePreview } from "./LivePreview";

export function Site({ channel, onError }: { channel: Channel; onError: (error: Error) => void }) {
  const [messages, setMessages] = useState<Message[]>([]);

  const [view, setView] = useState("chat");

  const load = useCallback(() => api.messages(channel.id).then(setMessages).catch(onError), [channel.id, onError]);

  useEffect(() => {
    load();
  }, [load]);

  const building = messages.some(({ status }) => status === "pending" || status === "in_progress");

  useEffect(() => {
    if (!building) return;
    const timer = setInterval(load, 2000);
    return () => clearInterval(timer);
  }, [building, load]);

  async function send(text: string) {
    await api.sendMessage(channel.id, text);
    await load();
  }

  return (
    <div className="site" data-view={view}>
      <SegmentedControl
        className="views"
        aria-label="View"
        items={[
          { value: "chat", label: "Chat" },
          { value: "preview", label: "Preview" },
        ]}
        value={view}
        onValueChange={setView}
      />
      <section className="talk">
        <Chat messages={messages} onRetry={(text) => send(text).catch(onError)} />
        <Composer placeholder="Ask for a change" onSend={send} onError={onError} />
      </section>
      <LivePreview channel={channel} building={building} onError={onError} />
    </div>
  );
}
