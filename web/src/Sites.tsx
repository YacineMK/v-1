import {
  Button,
  Dialog,
  Sidebar,
  SidebarContent,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuAction,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarTrigger,
} from "glisse";
import { useState } from "react";
import type { Channel } from "./api";
import { plus, trash } from "./icons";

interface Props {
  channels: Channel[];
  openId: number | null;
  onOpen: (id: number) => void;
  onNew: () => void;
  onDelete: (id: number) => void;
}

export function Sites({ channels, openId, onOpen, onNew, onDelete }: Props) {
  const [deleting, setDeleting] = useState<Channel | null>(null);

  return (
    <Sidebar
      aria-label="Sites"
      value={openId === null ? null : String(openId)}
      onValueChange={(id) => onOpen(Number(id))}
    >
      <SidebarHeader>
        <SidebarTrigger />
      </SidebarHeader>
      <SidebarContent>
        <SidebarMenu>
          <SidebarMenuItem>
            <SidebarMenuButton onClick={onNew}>
              {plus}
              <span>New site</span>
            </SidebarMenuButton>
          </SidebarMenuItem>
        </SidebarMenu>
        <SidebarGroup>
          <SidebarGroupLabel>Your sites</SidebarGroupLabel>
          <SidebarGroupContent>
            <SidebarMenu>
              {channels.map((channel) => (
                <SidebarMenuItem key={channel.id}>
                  <SidebarMenuButton value={String(channel.id)}>
                    <span dir="auto">{channel.name}</span>
                  </SidebarMenuButton>
                  <SidebarMenuAction aria-label={`Delete ${channel.name}`} onClick={() => setDeleting(channel)}>
                    {trash}
                  </SidebarMenuAction>
                </SidebarMenuItem>
              ))}
            </SidebarMenu>
          </SidebarGroupContent>
        </SidebarGroup>
      </SidebarContent>
      <Dialog
        open={deleting !== null}
        onOpenChange={() => setDeleting(null)}
        title="Delete this site?"
        description={deleting?.name}
        actions={
          <>
            <Button onClick={() => setDeleting(null)}>Cancel</Button>
            <Button
              destructive
              onClick={() => {
                onDelete(deleting!.id);
                setDeleting(null);
              }}
            >
              Delete
            </Button>
          </>
        }
      />
    </Sidebar>
  );
}
