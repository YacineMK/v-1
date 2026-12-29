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
    <div className="center new">
      <h1>What do you want to build?</h1>
      <Composer placeholder="A shop for running shoes, with dark mode" onSend={create} onError={onError} />
    </div>
  );
}
