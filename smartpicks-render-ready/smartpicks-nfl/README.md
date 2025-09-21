
# 🏈 SmartPicks - NFL Parlay Generator

This is a full-stack NFL betting app that uses real-time stats and odds to generate smart parlays. It's styled like FanDuel and DraftKings and is ready to deploy to [Render.com](https://render.com).

---

## ✅ Features

- Real-time NFL odds and schedules (via The Odds API)
- Smart parlay suggestions (low-risk and high-risk)
- React frontend + Flask backend
- Deploys to Render with one click via `render.yaml`

---

## 🚀 Quick Deploy Instructions (Render)

### 1. Upload to GitHub

1. Unzip this project
2. Create a new repo (e.g., `smartpicks-nfl`)
3. Push the full folder contents to GitHub

### 2. Deploy to Render

1. Go to [https://dashboard.render.com/blueprint](https://dashboard.render.com/blueprint)
2. Paste your GitHub repo URL
3. Click "Deploy to Render"
4. Set `ODDS_API_KEY` in backend environment variables (from [the-odds-api.com](https://the-odds-api.com))

---

## 🧠 Customization Tips

- To edit smart parlay logic → `backend/app.py > /api/parlays`
- To add team logos or stats → extend `frontend/App.js`
- Want AI tips? Ask ChatGPT to generate a model based on trends 🧠

---

Enjoy your app — ready for NFL Sundays! 🏈🔥💰
