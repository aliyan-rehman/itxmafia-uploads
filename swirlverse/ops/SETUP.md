# Free channel setup (about 20 minutes, $0)

## Part A: comments, replies, playlists, stats

This gives the GitHub Actions worker (`.github/workflows/swirlverse-ops.yml`) its own free access to your channel. It handles comments, replies, playlists, the altered-content setting and stats, so Zapier tasks are only spent on uploads.

1. Open https://console.cloud.google.com and sign in with the Google account that owns Swirlverse. Create a project called **Swirlverse Ops**.
2. Go to **APIs & Services → Library** and enable two APIs:
   - **YouTube Data API v3**
   - **YouTube Analytics API**
3. Go to **Google Auth Platform** (OAuth consent screen) and set it up:
   - **Get started**: user type **External**, app name "Swirlverse Ops", your email.
   - **Audience**: press **Publish app** so it is "In production". In "Testing" the token stops working after 7 days. You don't need Google's verification for your own account.
4. Go to **Clients → Create client** and fill it in:
   - type **Web application**
   - authorised redirect URI: `https://developers.google.com/oauthplayground`

   Then copy the **Client ID** and **Client secret**.
5. Open https://developers.google.com/oauthplayground and get the refresh token:
   1. Click the ⚙️ gear, tick **Use your own OAuth credentials**, and paste the ID and secret.
   2. In the left box "Input your own scopes", paste:
      `https://www.googleapis.com/auth/youtube.force-ssl https://www.googleapis.com/auth/yt-analytics.readonly`
   3. Click **Authorize APIs**, then pick the **Swirlverse** channel when Google asks which account or channel. The screen will say the app isn't verified. Click **Advanced → Go to Swirlverse Ops** and allow it.
   4. Click **Exchange authorization code for tokens**, then copy the **Refresh token**.
6. In GitHub, open `aliyan-rehman/itxmafia-uploads` → **Settings → Secrets and variables → Actions → New repository secret**. Add 3 secrets:
   - `YT_CLIENT_ID`
   - `YT_CLIENT_SECRET`
   - `YT_REFRESH_TOKEN`
7. Open the **Actions** tab → **swirlverse-ops** → **Run workflow**. A green run that changes `swirlverse/ops/stats.json` means it works.

The secrets stay private even though the repo is public. Never paste them into a file.
Uploading stays on Zapier: videos uploaded through an unaudited Google project are locked to private, and comments are not affected by that rule.

## Part B: second daily Short via Pipedream (free plan)
Zapier's free plan covers 48 uploads a month: the 5 PM Short and the long videos. The 10:30 PM Short is uploaded through a free Pipedream workflow instead, and the GitHub worker calls it.

1. Sign up at https://pipedream.com (free) and create a **new workflow**.
2. Trigger: **HTTP / Webhook → New requests**, with **HTTP Response** set to "Return a custom response from your workflow". Copy the trigger URL.
3. Add a step: **Python → Run Python code**. Paste all of `swirlverse/ops/pipedream_step.py`. Replace `PASTE_THE_SAME_RANDOM_TEXT_YOU_SAVE_AS_PD_SECRET` with your secret (any long random text; Claude gave you one in chat).
4. In the same step, click **+ Add an app** → **YouTube Data API** → connect it with the **Swirlverse** channel. The app's name must be `youtube_data_api`, as in the code.
5. In the workflow **Settings**, set the timeout to **300 seconds**. Then **Deploy**.
6. In GitHub, add 2 more repository secrets:
   - `PD_WEBHOOK_URL`: the trigger URL
   - `PD_SECRET`: the same random text
7. Tell Claude "Pipedream done". Claude runs one test upload and checks that it comes out public.

## Part C: auto-post every Short as an Instagram Reel and a Facebook Reel (free)
Uses Meta's own publishing API from the GitHub worker, with no Zapier or Pipedream.
1. **Instagram app:** Settings → *Account type and tools* → **Switch to professional account** → **Creator** (category Education).
2. **Facebook Page:** at https://www.facebook.com/pages/create, create a Page called **Swirlverse**. Then on the Page go to **Settings → Linked accounts → Instagram → Connect** and log in to @swirl.verse.
3. **Meta app:** at https://developers.facebook.com/apps, click **Create app**.
   - Name it "Swirlverse Ops". For the use case pick **Other**, then type **Business**.
   - Don't submit anything for review. The app stays in Development mode, which is fine for your own account.
4. **Get a token:** open https://developers.facebook.com/tools/explorer.
   1. Pick your app at the top right.
   2. Under *User or Page*, choose **Get User Access Token**.
   3. Tick these permissions: `instagram_basic`, `instagram_content_publish`, `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`, `business_management`.
   4. Click **Generate Access Token** and allow everything for the Swirlverse Page and @swirl.verse.
5. **Make it permanent:**
   1. Click the ⓘ next to the token → **Open in Access Token Tool** → **Extend Access Token** at the bottom. Copy the long-lived token.
   2. Paste it back into the Explorer's token box and run:
      `me/accounts?fields=id,name,access_token,instagram_business_account`
   3. From the Swirlverse row, copy three values:
      - the **access_token** (a Page token that doesn't expire)
      - the Page **id**
      - the **instagram_business_account → id**
6. **Save in GitHub** (Settings → Secrets → Actions):
   - `IG_TOKEN`: the Page access_token
   - `IG_USER_ID`: the instagram_business_account id
   - `FB_PAGE_ID`: the Page id
7. Tell Claude "Instagram done". Claude posts one existing Short as a test Reel on both.

## Part D: Buffer for the 7:30 AM and 10:30 PM Shorts (free, replaces Pipedream)
Pipedream started answering 503 on 2026-12-04. Buffer's free plan can publish YouTube Shorts and includes an API key.
1. Sign up at https://buffer.com (free plan) with your Google account.
2. Go to **Channels → Connect a channel → YouTube** and pick the **Swirlverse** channel. Log in to the Google account that owns it in another tab first.
3. Go to **Settings → API** (https://publish.buffer.com/settings/api), click **Create API key**, and copy it.
4. In GitHub (Settings → Secrets → Actions), add `BUFFER_API_KEY`.
5. **Instagram and Facebook (optional, same free account; the free plan allows 3 channels):** Channels → Connect → **Instagram → Professional account via Instagram login** (@swirl.verse), and → **Facebook Page** (Swirlverse). Every Short then also goes out as a Reel on both. Meta API Part C is not needed.
6. Tell Claude "Buffer done". Claude posts the waiting Short as a live test.
The worker then uses Buffer automatically: it uploads the Short, finds it on the channel, sets the custom thumbnail with your own Google access, and does the playlist, first comment and Reels as before.

## Part E: AI thumbnails with Gemini (Nano Banana), free key
1. Go to https://aistudio.google.com/apikey with your Google account and click **Create API key**. **Do NOT add billing or a payment card**; without billing it can never charge you.
2. In GitHub (Settings → Secrets → Actions), add `GEMINI_API_KEY`.
3. Tell Claude "Gemini done". Claude restyles one existing thumbnail as a test. If Google gives no free image quota, the result says so and nothing changes.
