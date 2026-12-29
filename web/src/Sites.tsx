import {
  Button,
  Sidebar,
  SidebarContent,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarTrigger,
} from "glisse";
import type { Channel } from "./api";
import { plus } from "./icons";

interface Props {
  channels: Channel[];
  openId: number | null;
  onOpen: (id: number) => void;
  onNew: () => void;
}

export function Sites({ channels, openId, onOpen, onNew }: Props) {
  return (
    <Sidebar aria-label="Sites" value={openId === null ? null : String(openId)} onValueChange={(id) => onOpen(Number(id))}>
      <SidebarHeader>
        <SidebarTrigger />
        <Button icon={plus} aria-label="New site" onClick={onNew} />
      </SidebarHeader>
      <SidebarContent>
        <SidebarGroup>
          <SidebarGroupLabel>Your sites</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              {channels.map((channel) => (
                <SidebarMenuItem key={channel.id}>
                  <SidebarMenuButton value={String(channel.id)}>
                    <span dir="auto">{channel.name}</span>
                  </SidebarMenuButton>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>
    </Sidebar>
  );
}
