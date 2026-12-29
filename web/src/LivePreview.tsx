import { useEffect, useState } from "react";
import { api, type Preview } from "./api";

export function LivePreview({ channelId, building }: { channelId: number; building: boolean }) {
  const [preview, setPreview] = useState<Preview | null>(null);

  useEffect(() => {
    api.preview(channelId).then(setPreview, () => setPreview(null));
  }, [channelId, building]);

  return (
    <section className="preview" aria-label="Preview">
      {preview ? (
        <iframe
          src={preview.url}
          title="Your site"
          sandbox="allow-scripts allow-same-origin allow-forms allow-popups"
        />
      ) : (
        <p>Your site appears here after the first build.</p>
      )}
    </section>
  );
}
