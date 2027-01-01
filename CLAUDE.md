# Store ad kit
Goal: make one store photo, then one 7-second 9:16 Muse Video 2 clip through API Mart.

1. Check that APIMART_API_KEY is set without printing it. If it isn't, ask Jesseka to set it in her own terminal. Never ask her to paste it in chat.
2. Run `python3 run.py photo`. Show her refs/Image1_store.png and wait for her OK. To redo it, delete that file and run it again.
3. After she says yes, run `python3 run.py clip1`. This spends credits, so run it once per approval.
4. Show her the clip in output/.

If a run stops partway, run the same command again. It resumes the saved task and does not pay twice.
If she has a photo of a real store with the woman in it, put it in refs/ as Image1_store.jpg and skip step 2. Keep only one Image1 file.
