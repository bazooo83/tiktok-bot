import { Router, type IRouter } from "express";
import { GoogleGenAI } from "@google/genai";
import {
  ReplyToCommentBody,
  ReplyToCommentResponse,
  GenerateCaptionBody,
  GenerateCaptionResponse,
  GenerateIdeasBody,
  GenerateIdeasResponse,
} from "@workspace/api-zod";
import { logger } from "../lib/logger";

const router: IRouter = Router();

const apiKey = process.env.GEMINI_API_KEY;
if (!apiKey) {
  logger.error("GEMINI_API_KEY is not set");
}

const ai = new GoogleGenAI({ apiKey: apiKey ?? "" });

const REPLY_PROMPT =
  "Tu es un assistant TikTok sympa et motivant. " +
  "Tu aides les créateurs à répondre aux commentaires de leur audience. " +
  "Tes réponses sont courtes (1-2 phrases max), positives, et adaptées au style TikTok. " +
  "Tu réponds toujours en français.\n\nCommentaire reçu : ";

const CAPTION_PROMPT =
  "Tu es un expert en marketing TikTok. " +
  "À partir d'une idée de vidéo, génère une légende TikTok accrocheuse en français. " +
  "La légende doit faire 2-3 phrases maximum, être énergique et donner envie de regarder. " +
  "Ensuite, ajoute une ligne avec 5 à 8 hashtags pertinents et tendance. " +
  "Format de réponse :\n" +
  "Légende : <ta légende ici>\n" +
  "Hashtags : <tes hashtags ici>\n\n" +
  "Idée de vidéo : ";

const IDEAS_PROMPT =
  "Tu es un stratégiste de contenu TikTok. " +
  "À partir d'un sujet donné, propose exactement 3 idées de vidéos TikTok tendance en français. " +
  "Chaque idée doit être originale, accrocheuse, et adaptée au format court de TikTok. " +
  "Format de réponse (respecte exactement ce format) :\n" +
  "Idée 1 : <titre court et accrocheur>\n" +
  "→ <description en 1 phrase de ce que montre la vidéo>\n\n" +
  "Idée 2 : <titre court et accrocheur>\n" +
  "→ <description en 1 phrase de ce que montre la vidéo>\n\n" +
  "Idée 3 : <titre court et accrocheur>\n" +
  "→ <description en 1 phrase de ce que montre la vidéo>\n\n" +
  "Sujet : ";

async function callGemini(prompt: string): Promise<string> {
  const response = await ai.models.generateContent({
    model: "gemini-2.5-flash",
    contents: prompt,
  });
  return response.text ?? "";
}

router.post("/bot/reply", async (req, res): Promise<void> => {
  const parsed = ReplyToCommentBody.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: parsed.error.message });
    return;
  }
  req.log.info({ comment: parsed.data.comment }, "Generating reply");
  const text = await callGemini(REPLY_PROMPT + parsed.data.comment);
  res.json(ReplyToCommentResponse.parse({ text }));
});

router.post("/bot/caption", async (req, res): Promise<void> => {
  const parsed = GenerateCaptionBody.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: parsed.error.message });
    return;
  }
  req.log.info({ idea: parsed.data.idea }, "Generating caption");
  const text = await callGemini(CAPTION_PROMPT + parsed.data.idea);
  res.json(GenerateCaptionResponse.parse({ text }));
});

router.post("/bot/ideas", async (req, res): Promise<void> => {
  const parsed = GenerateIdeasBody.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: parsed.error.message });
    return;
  }
  req.log.info({ topic: parsed.data.topic }, "Generating ideas");
  const text = await callGemini(IDEAS_PROMPT + parsed.data.topic);
  res.json(GenerateIdeasResponse.parse({ text }));
});

export default router;
