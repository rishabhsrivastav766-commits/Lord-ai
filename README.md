# LORD AI by Rishabh

## Deploy on Render (Android-friendly)
1. Create a GitHub repository and upload these files, keeping `app.py`, `requirements.txt`, `render.yaml`, and the `templates` folder at the repository root.
2. In Render, choose **New + → Blueprint**, connect the GitHub repository, and deploy.
3. In the Render service's Environment settings, add `OPENAI_API_KEY` with your API key. Never put the key in GitHub or in the HTML.
4. Open the `https://...onrender.com` URL shown by Render.

The OpenAI API is billed separately from a ChatGPT subscription. Ask a parent/guardian to help review API billing and usage limits before adding a key. Do not share the key or make it public.
