import { GoogleGenerativeAI } from "@google/generative-ai";

const getClient = () => {
  const apiKey = import.meta.env.VITE_API_KEY;
  if (!apiKey || apiKey === 'PLACEHOLDER_API_KEY') {
    throw new Error("VITE_API_KEY is not set. Please get a Google AI API key from https://makersuite.google.com/app/apikey and replace PLACEHOLDER_API_KEY in .env.local");
  }
  return new GoogleGenerativeAI(apiKey);
};

export const generateMotivationalMessage = async (
  goal: string,
  context: string,
  time: string
): Promise<string> => {
  console.log('🤖 GeminiService: Generating message for:', { goal, context, time });

  try {
    const ai = getClient();
    console.log('🔑 Gemini client initialized');

    // Fallback for empty inputs
    const safeGoal = goal || "wake up on time";
    const safeContext = context || "start a productive day";

    const prompt = `
      You are a high-energy motivational strict coach. 
      The user should waking up at ${time}.
      Their goal is: "${safeGoal}".
      The context/reason is: "${safeContext}".
      
      generate a short and punchy wake-up message that motivates them to get out of bed and pursue their goal.
      you can be sarcastic and funny on the things mentioned in the context/reason to make them wake up.
    `;

    const model = ai.getGenerativeModel({ model: 'gemini-1.5-flash' });
    console.log('📡 Making API call to Gemini...');
    const result = await model.generateContent(prompt);
    const response = await result.response;
    const message = response.text() || "Wake up! Today is a new opportunity to achieve your goals.";
    console.log('✅ Gemini response received:', message.substring(0, 50) + '...');
    return message;
  } catch (error) {
    console.error("❌ Gemini API Error:", error);
    // Provide a personalized fallback based on the goal
    const safeGoal = goal || "start your day";
    return `Time to wake up and ${safeGoal}! You've got this!`;
  }
};