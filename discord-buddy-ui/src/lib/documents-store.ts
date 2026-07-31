import { documentSeed } from "@/components/discord/data";
import { createChannelStore } from "@/lib/shared-store";

export const documentsStore = createChannelStore(documentSeed, "discord-buddy-ui:documents");
