import { cleanup, fireEvent, render, screen, waitFor } from "@testing-library/react";
import { afterEach, beforeEach, expect, test, vi } from "vitest";
import { api, type Message } from "./api";
import { App } from "./App";

const message = (id: number, text: string, rest: Partial<Message> = {}): Message => ({
  id,
  channel_id: 1,
  message: text,
  is_system: false,
  status: "completed",
  created_at: "2026-01-01T00:00:00Z",
  ...rest,
});
const shop = { id: 1, name: "Shoe shop", created_at: "2026-01-01T00:00:00Z" };
let messages: Message[];

beforeEach(() => {
  history.replaceState(null, "", "/");
  Element.prototype.scrollIntoView = vi.fn();
  vi.stubGlobal(
    "ResizeObserver",
    class {
      observe() {}
      unobserve() {}
      disconnect() {}
    },
  );
  HTMLCanvasElement.prototype.getContext = () => null;
  HTMLDialogElement.prototype.showModal = function () {
    this.open = true;
  };
  HTMLDialogElement.prototype.close = function () {
    this.open = false;
  };
  vi.stubGlobal("matchMedia", () => ({ matches: false, addEventListener() {}, removeEventListener() {} }));
  messages = [];
  vi.spyOn(api, "channels").mockResolvedValue([]);
  vi.spyOn(api, "createChannel").mockResolvedValue(shop);
  vi.spyOn(api, "messages").mockImplementation(async () => messages);
  vi.spyOn(api, "preview").mockRejectedValue(new Error("This channel has no site yet"));
  vi.spyOn(api, "sendMessage").mockImplementation(async (_, text) => {
    messages = [...messages, message(messages.length + 1, text, { status: "pending" })];
    return messages.at(-1)!;
  });
});

afterEach(cleanup);

const type = (text: string) => {
  const box = screen.getByLabelText("Message");
  fireEvent.change(box, { target: { value: text } });
  fireEvent.keyDown(box, { key: "Enter" });
};

test("the first message creates a site and shows the answer when it is ready", async () => {
  render(<App />);
  await screen.findByText("What do you want to build?");
  type("Shoe shop");
  await screen.findByText("Waiting for the agents");
  expect(api.createChannel).toHaveBeenCalledWith("Shoe shop");

  messages = [message(1, "Shoe shop"), message(2, "Done. Preview: http://site.test", { is_system: true })];
  vi.mocked(api.preview).mockResolvedValue({ url: "http://site.test", status: "ready" });
  const link = await screen.findByRole("link", { name: "http://site.test" }, { timeout: 4000 });
  expect(link.getAttribute("href")).toBe("http://site.test");
  expect((await screen.findByTitle("Your site")).getAttribute("src")).toBe("http://site.test");
});

test("a failed build can be sent again", async () => {
  history.replaceState(null, "", "#1");
  vi.mocked(api.channels).mockResolvedValue([shop]);
  messages = [message(1, "Shoe shop", { status: "failed" })];
  render(<App />);
  fireEvent.click(await screen.findByRole("button", { name: "Try again" }));
  await waitFor(() => expect(api.sendMessage).toHaveBeenCalledWith(1, "Shoe shop"));
});

test("the text stays when sending fails", async () => {
  vi.mocked(api.createChannel).mockRejectedValue(new Error("Database is down"));
  render(<App />);
  await screen.findByText("What do you want to build?");
  type("Shoe shop");
  await screen.findByText("Database is down");
  expect((screen.getByLabelText("Message") as HTMLTextAreaElement).value).toBe("Shoe shop");
});
