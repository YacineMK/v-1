import { Button, Glass, Input } from "glisse";
import { useState, type FormEvent } from "react";
import { api, ApiError, forgetKey, saveKey } from "./api";

export function SignIn({ onSignedIn }: { onSignedIn: () => void }) {
  const [key, setKey] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    saveKey(key.trim());
    try {
      await api.channels();
      onSignedIn();
    } catch (error) {
      forgetKey();
      setError(error instanceof ApiError && error.status === 401 ? "This key is not right." : (error as Error).message);
      setLoading(false);
    }
  }

  return (
    <main className="center">
      <Glass className="card">
        <form onSubmit={submit}>
          <h1>Website Builder</h1>
          <label htmlFor="key">API key</label>
          <Input id="key" type="password" size="lg" value={key} onValueChange={setKey} autoComplete="current-password" autoFocus required />
          {error && <p role="alert">{error}</p>}
          <Button type="submit" variant="filled" size="lg" loading={loading}>
            Sign in
          </Button>
        </form>
      </Glass>
    </main>
  );
}
