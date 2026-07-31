import { announcementSeed } from "@/components/discord/data";
import { createChannelStore } from "@/lib/shared-store";

export const announcementsStore = createChannelStore(
  announcementSeed,
  "discord-buddy-ui:announcements",
);
