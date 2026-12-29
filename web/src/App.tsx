import { Button, Dialog, SidebarInset, SidebarProvider, Spinner } from "glisse";
import { useCallback, useEffect, useState } from "react";
import { api, type Channel } from "./api";
import { NewSite } from "./NewSite";
import { Site } from "./Site";
import { Sites } from "./Sites";

export function App() {
  const [channels, setChannels] = useState<Channel[] | null>(null);
  const [error, setError] = useState("");
  const [openId, setOpenId] = useState(Number(location.hash.slice(1)) || null);

  const onError = useCallback((error: Error) => setError(error.message), []);

  useEffect(() => {
    api.channels().then(setChannels).catch(onError);
  }, [onError]);

  useEffect(() => {
    history.replaceState(null, "", openId === null ? "/" : `#${openId}`);
  }, [openId]);

  const problem = (
    <Dialog
      open={error !== ""}
      onOpenChange={() => setError("")}
      title="Something went wrong"
      description={error}
      actions={<Button onClick={() => setError("")}>OK</Button>}
    />
  );

  if (channels === null) {
    return (
      <main className="relative grid h-full place-content-center">
        <Spinner size="lg" aria-label="Loading your sites" />
        {problem}
      </main>
    );
  }

  function open(channel: Channel) {
    setChannels((all) => [...(all ?? []), channel]);
    setOpenId(channel.id);
  }

  function remove(id: number) {
    api
      .deleteChannel(id)
      .then(() => {
        setChannels((all) => all && all.filter((channel) => channel.id !== id));
        setOpenId((open) => (open === id ? null : open));
      })
      .catch(onError);
  }

  const channel = channels.find(({ id }) => id === openId);
  return (
    <SidebarProvider className="relative h-full">
      <Sites
        channels={channels.toReversed()}
        openId={openId}
        onOpen={setOpenId}
        onNew={() => setOpenId(null)}
        onDelete={remove}
      />
      <SidebarInset>
        {channel ? (
          <Site key={channel.id} channel={channel} onError={onError} />
        ) : (
          <NewSite onCreated={open} onError={onError} />
        )}
      </SidebarInset>
      {problem}
    </SidebarProvider>
  );
}
