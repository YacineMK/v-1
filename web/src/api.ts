export interface Channel {
  id: number;
  name: string;
  created_at: string;
}

export interface Message {
  id: number;
  channel_id: number;
  message: string;
  is_system: boolean;
  status: "pending" | "in_progress" | "completed" | "failed";
  created_at: string;
}

export interface Preview {
  url: string;
  status: string;
}

export class ApiError extends Error {
  status: number;

  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

const KEY = "api-key";
export const getKey = () => localStorage.getItem(KEY);
export const saveKey = (key: string) => localStorage.setItem(KEY, key);
export const forgetKey = () => localStorage.removeItem(KEY);

async function request(path: string, method = "GET", body?: object): Promise<Response> {
  const response = await fetch(`/v1${path}`, {
    method,
    headers: { Authorization: `Bearer ${getKey()}`, "Content-Type": "application/json" },
    body: body && JSON.stringify(body),
  });
  if (!response.ok) {
    const detail = await response.json().then((error) => error.detail, () => null);
    throw new ApiError(response.status, typeof detail === "string" ? detail : `The server answered ${response.status}`);
  }
  return response;
}

const json = async <T>(response: Promise<Response>): Promise<T> => (await response).json();

export const api = {
  channels: () => json<Channel[]>(request("/channels")),
  createChannel: (name: string) => json<Channel>(request("/channels", "POST", { name })),
  deleteChannel: (id: number) => request(`/channels/${id}`, "DELETE"),
  messages: (id: number) => json<Message[]>(request(`/channels/${id}/messages`)),
  sendMessage: (id: number, message: string) => json<Message>(request("/messages", "POST", { channel_id: id, message })),
  preview: (id: number) => json<Preview>(request(`/channels/${id}/preview`)),
  download: async (id: number) => (await request(`/channels/${id}/download`)).blob(),
};
