import { Button, Dialog, SidebarInset, SidebarProvider, Spinner } from "glisse";
import { useCallback, useEffect, useState } from "react";
import { api, ApiError, type Channel } from "./api";
import { Site } from "./Site";
import { Sites } from "./Sites";

export function Builder({ onSignOut }: { onSignOut: () => void }) {
  const [channels, setChannels] = useState<Channel[] | null>(null);
  const [error, setError] = useState("");
  const [openId, setOpenId] = useState(Number(location.hash.slice(1)) || null);

  const onError = useCallback(
    (error: Error) => {
      if (error instanceof ApiError && error.status === 401) onSignOut();
      else setError(error.message);
    },
    [onSignOut],
  );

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
      <main className="center">
        <Spinner size="lg" aria-label="Loading your sites" />
        {problem}
      </main>
    );
  }

  const channel = channels.find(({ id }) => id === openId);
  return (
    <SidebarProvider className="builder">
      <Sites channels={channels.toReversed()} openId={openId} onOpen={setOpenId} onSignOut={onSignOut} />
      <SidebarInset>{channel && <Site key={channel.id} channel={channel} onError={onError} />}</SidebarInset>
      {problem}
    </SidebarProvider>
  );
}
