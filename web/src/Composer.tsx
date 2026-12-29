import { Button, Glass } from "glisse";
import { useState, type FormEvent } from "react";
import { send } from "./icons";

interface Props {
  placeholder: string;
  onSend: (text: string) => Promise<void>;
  onError: (error: Error) => void;
}

export function Composer({ placeholder, onSend, onError }: Props) {
  const [text, setText] = useState("");
  const [sending, setSending] = useState(false);

  async function submit(event?: FormEvent) {
    event?.preventDefault();
    if (sending || !text.trim()) return;
    setSending(true);
    try {
      await onSend(text.trim());
      setText("");
    } catch (error) {
      onError(error as Error);
    } finally {
      setSending(false);
    }
  }

  return (
    <Glass className="rounded-3xl p-2">
      <form onSubmit={submit} className="flex items-end gap-2">
        <textarea
          className="field-sizing-content max-h-50 min-w-0 flex-1 resize-none rounded-2xl px-2.5 py-2 outline-(--lg-fill) placeholder:text-neutral-800"
          aria-label="Message"
          placeholder={placeholder}
          value={text}
          onChange={(event) => setText(event.target.value)}
          onKeyDown={(event) => {
            if (event.key === "Enter" && !event.shiftKey && !event.nativeEvent.isComposing) {
              event.preventDefault();
              submit();
            }
          }}
          rows={2}
          maxLength={20000}
          dir="auto"
        />
        <Button
          type="submit"
          variant="filled"
          size="lg"
          icon={send}
          aria-label="Send"
          loading={sending}
          disabled={!text.trim()}
        />
      </form>
    </Glass>
  );
}
