# 🔑 API Key Setup Instructions

## Required: OpenAI API Key

### Step 1: Get Your API Key
1. Go to: https://platform.openai.com/
2. Sign up or log in
3. Navigate to: https://platform.openai.com/api-keys
4. Click "Create new secret key"
5. Copy the key (starts with `sk-...`)

### Step 2: Create .env File
Create a file named `.env` in this directory with:

```
OPENAI_API_KEY=sk-your-actual-key-here
```

**Replace `sk-your-actual-key-here` with your actual API key!**

### Step 3: Verify
The notebook will automatically load this key when you run it.

## Cost Information
- **GPT-3.5-turbo:** ~$0.001-0.002 per request
- **Estimated cost for 30% testing:** $0.50 - $2.00
- **Free credits:** $5 for new accounts

## Security Note
⚠️ **Never share your `.env` file or commit it to git!**
The `.env` file is already in `.gitignore`.
