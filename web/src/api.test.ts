import { expect, test, vi } from "vitest";
import { api } from "./api";

const respond = (status: number, body: string) =>
  vi.stubGlobal(
    "fetch",
    vi.fn(async () => new Response(body, { status })),
  );

test("sends the message", async () => {
  respond(200, '{"id": 7}');
  expect(await api.sendMessage(3, "Hi")).toEqual({ id: 7 });
  const [url, init] = vi.mocked(fetch).mock.calls[0];
  expect(url).toBe("/v1/messages");
  expect(init?.body).toBe('{"channel_id":3,"message":"Hi"}');
});

test("shows the reason the api gives", async () => {
  respond(404, '{"detail": "Channel not found"}');
  await expect(api.messages(9)).rejects.toThrow("Channel not found");
});

test("survives errors that are not json", async () => {
  respond(502, "<html>Bad gateway</html>");
  await expect(api.channels()).rejects.toThrow("The server answered 502");
});
