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
    <div className="relative grid h-full grid-rows-[auto_minmax(0,1fr)] gap-4 p-4 lg:grid-cols-[minmax(300px,380px)_1fr] lg:grid-rows-1">
      <SegmentedControl
        className="justify-self-center lg:hidden"
        aria-label="View"
        items={[
          { value: "chat", label: "Chat" },
          { value: "preview", label: "Preview" },
        ]}
        value={view}
        onValueChange={setView}
      />
      <section className={`min-h-0 flex-col gap-3 lg:flex ${view === "chat" ? "flex" : "hidden"}`}>
        <Chat messages={messages} onRetry={(text) => send(text).catch(onError)} />
        <Composer placeholder="Ask for a change" onSend={send} onError={onError} />
      </section>
      <LivePreview channel={channel} building={building} shown={view === "preview"} onError={onError} />
    </div>
  );
}
