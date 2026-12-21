import { REST, Routes, SlashCommandBuilder } from "discord.js";

const token = process.env.DISCORD_TOKEN;
const clientId = process.env.CLIENT_ID;
const guildId = process.env.GUILD_ID;

if (!token || !clientId) {
  throw new Error("Saknar DISCORD_TOKEN eller CLIENT_ID i miljövariablerna.");
}

const commands = [
  new SlashCommandBuilder()
    .setName("ping")
    .setDescription("Svarar med Pong!")
    .toJSON(),
];

const rest = new REST({ version: "10" }).setToken(token);

if (guildId) {
  await rest.put(Routes.applicationGuildCommands(clientId, guildId), { body: commands });
  console.log("Registrerade /ping på testservern (GUILD_ID).");
} else {
  await rest.put(Routes.applicationCommands(clientId), { body: commands });
  console.log("Registrerade /ping globalt (kan ta upp till en timme).");
}
