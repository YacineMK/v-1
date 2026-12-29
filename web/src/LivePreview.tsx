import { Toolbar, ToolbarTitle } from "glisse";
import { useEffect, useState } from "react";
import { api, type Channel, type Preview } from "./api";
import { download, external, reload } from "./icons";

interface Props {
  channel: Channel;
  building: boolean;
  shown: boolean;
  onError: (error: Error) => void;
}

export function LivePreview({ channel, building, shown, onError }: Props) {
  const [preview, setPreview] = useState<Preview | null>(null);

  const [version, setVersion] = useState(0);

  useEffect(() => {
    api.preview(channel.id).then(setPreview, () => setPreview(null));
  }, [channel.id, building]);

  async function save() {
    try {
      const link = document.createElement("a");
      link.href = URL.createObjectURL(await api.download(channel.id));
      link.download = `site-${channel.id}.zip`;
      link.click();
      URL.revokeObjectURL(link.href);
    } catch (error) {
      onError(error as Error);
    }
  }

  return (
    <section className={`min-w-0 flex-col gap-3 lg:flex ${shown ? "flex" : "hidden"}`} aria-label="Preview">
      <Toolbar
        aria-label="Site"
        items={[
          <ToolbarTitle key="title" title={channel.name} subtitle={preview?.status} />,
          "spacer",
          [
            { label: "Reload", icon: reload, onSelect: () => setVersion(version + 1), disabled: !preview },
            { label: "Download the code", icon: download, onSelect: save, disabled: !preview },
            { label: "Open in a new tab", icon: external, href: preview?.url, target: "_blank", disabled: !preview },
          ],
        ]}
      />
      <div className="grid flex-1 place-items-center overflow-hidden rounded-2xl bg-white/85">
        {preview ? (
          <iframe
            key={version}
            src={preview.url}
            className="size-full bg-white"
            title="Your site"
            sandbox="allow-scripts allow-same-origin allow-forms allow-popups"
          />
        ) : (
          <p>Your site appears here after the first build.</p>
        )}
      </div>
    </section>
  );
}
