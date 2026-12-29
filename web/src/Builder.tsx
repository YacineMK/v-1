import { SidebarInset, SidebarProvider, Spinner } from "glisse";
import { useEffect, useState } from "react";
import { api, type Channel } from "./api";
import { Sites } from "./Sites";

export function Builder() {
  const [channels, setChannels] = useState<Channel[] | null>(null);
  const [openId, setOpenId] = useState(Number(location.hash.slice(1)) || null);

  useEffect(() => {
    api.channels().then(setChannels);
  }, []);

  useEffect(() => {
    history.replaceState(null, "", openId === null ? "/" : `#${openId}`);
  }, [openId]);

  if (channels === null) {
    return (
      <main className="center">
        <Spinner size="lg" aria-label="Loading your sites" />
      </main>
    );
  }

  const channel = channels.find(({ id }) => id === openId);
  return (
    <SidebarProvider className="builder">
      <Sites channels={channels.toReversed()} openId={openId} onOpen={setOpenId} />
      <SidebarInset>{channel?.name}</SidebarInset>
    </SidebarProvider>
  );
}
