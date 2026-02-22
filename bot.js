const { Client, GatewayIntentBits, ChannelType } = require('discord.js');
const { exec } = require('child_process');
const fs = require('fs');
const axios = require('axios');
const path = require('path');
require('dotenv').config();
console.log("BOT_TOKEN FROM ENV:", process.env.CAREER_BOT_TOKEN);

const client = new Client({
    intents: [
        GatewayIntentBits.Guilds,
        GatewayIntentBits.GuildMessages,
        GatewayIntentBits.MessageContent
    ]
});

// Used to keep track of user-thread mapping (simple in-memory store)
const activeThreads = new Map();

client.once('ready', () => {
    console.log(`🤖 Bot logged in as ${client.user.tag}`);
});

client.on('messageCreate', async (message) => {
    if (message.author.bot) return;

    // ✅ If message came from a private thread, handle it as usual
    if (message.channel.type === ChannelType.PrivateThread) {
        let filePath = null;

        if (message.attachments.size > 0) {
            const pdfAttachment = message.attachments.find(att => att.contentType === 'application/pdf');
            if (pdfAttachment) {
                const fileName = `${Date.now()}_${pdfAttachment.name}`;
                const saveDir = path.join(__dirname, 'temp_uploads');
                filePath = path.join(saveDir, fileName);
                fs.mkdirSync(saveDir, { recursive: true });

                try {
                    const response = await axios.get(pdfAttachment.url, { responseType: 'stream' });
                    const writer = fs.createWriteStream(filePath);
                    response.data.pipe(writer);

                    await new Promise((resolve, reject) => {
                        writer.on('finish', resolve);
                        writer.on('error', reject);
                    });

                    console.log(`📥 PDF saved: ${filePath}`);
                } catch (err) {
                    console.error('❌ Failed to download file:', err.message);
                    await message.channel.send("⚠️ Couldn't download the PDF.");
                    return;
                }
            }
        }

        const userInput = message.content.replace(/"/g, '\\"');
        const cmd = filePath
            ? `python run.py "${userInput}" "${filePath}"`
            : `python run.py "${userInput}"`;

        exec(cmd, { cwd: __dirname }, async (error, stdout, stderr) => {
            if (filePath) {
                try {
                    fs.unlinkSync(filePath);
                    console.log(`🧹 Deleted: ${filePath}`);
                } catch (err) {
                    console.warn(`⚠️ Could not delete file: ${err.message}`);
                }
            }

            if (error) {
                console.error(`❌ exec error: ${error.message}`);
                await message.channel.send("⚠️ Sorry, I couldn't generate a reply.");
                return;
            }

            if (stderr) {
                console.warn(`⚠️ stderr: ${stderr}`);
            }

            const reply = stdout.trim();
            if (!reply) {
                await message.channel.send("⚠️ Got an empty reply.");
                return;
            }

            const chunks = reply.match(/[\s\S]{1,1990}/g);
            for (const chunk of chunks) {
                await message.channel.send(chunk);
            }
        });

        return; // ✅ Stop here so it doesn't fall through
    }

    // ✅ Only activate in #career-assistant public channel
    if (message.channel.name === 'career-assistant') {
        let thread = activeThreads.get(message.author.id);

        if (!thread || !client.channels.cache.get(thread.id)) {
            // 🔁 Try to find an existing active thread by name
            const threads = await message.channel.threads.fetchActive();
            thread = threads.threads.find(t => t.name === `career-assist-${message.author.username}`);

            if (thread) {
                activeThreads.set(message.author.id, thread);
            } else {
                // 🆕 Create a new private thread
                thread = await message.channel.threads.create({
                    name: `career-assist-${message.author.username}`,
                    autoArchiveDuration: 1440, // 24 hours
                    type: ChannelType.PrivateThread,
                    invitable: false
                });

                await thread.members.add(message.author.id);
                activeThreads.set(message.author.id, thread);

                await thread.send(`👋 Hi ${message.author.username}! This is your private career assistant chat. Ask anything here!`);
            }

            // 🧹 Delete the original message in #career-assistant
            await message.delete().catch(() => {});
        }

        return; // ✅ Prevent main channel response
    }
});

client.login(process.env.CAREER_BOT_TOKEN);
