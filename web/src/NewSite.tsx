import { api, type Channel } from "./api";
import { Composer } from "./Composer";

interface Props {
  onCreated: (channel: Channel) => void;
  onError: (error: Error) => void;
}

export function NewSite({ onCreated, onError }: Props) {
  async function create(text: string) {
    const channel = await api.createChannel(text.slice(0, 60));
    await api.sendMessage(channel.id, text);
    onCreated(channel);
  }

  return (
    <div className="relative grid min-h-full grid-cols-[min(560px,100%)] place-content-center gap-5 p-6">
      <h1 className="text-4xl font-bold tracking-tight">What do you want to build?</h1>
      <Composer placeholder="A shop for running shoes, with dark mode" onSend={create} onError={onError} />
    </div>
  );
}
