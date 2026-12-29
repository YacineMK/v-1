import { Toolbar, ToolbarTitle } from "glisse";
import { useEffect, useState } from "react";
import { api, type Channel, type Preview } from "./api";
import { external, reload } from "./icons";

export function LivePreview({ channel, building }: { channel: Channel; building: boolean }) {
  const [preview, setPreview] = useState<Preview | null>(null);

  const [version, setVersion] = useState(0);

  useEffect(() => {
    api.preview(channel.id).then(setPreview, () => setPreview(null));
  }, [channel.id, building]);

  return (
    <section className="show" aria-label="Preview">
      <Toolbar
        aria-label="Site"
        items={[
          <ToolbarTitle key="title" title={channel.name} subtitle={preview?.status} />,
          "spacer",
          [
            { label: "Reload", icon: reload, onSelect: () => setVersion(version + 1), disabled: !preview },
            { label: "Open in a new tab", icon: external, href: preview?.url, target: "_blank", disabled: !preview },
          ],
        ]}
      />
      <div className="preview">
        {preview ? (
          <iframe
            key={version}
            src={preview.url}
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
