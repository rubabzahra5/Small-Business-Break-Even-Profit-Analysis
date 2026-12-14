# Deploy on Streamlit Community Cloud

Follow these steps exactly. The most important detail is that **the Streamlit main file path must be `streamlit_app.py`**.

## 1. Unzip the project

Unzip `small-business-break-even-streamlit.zip` on your computer.

Open the unzipped files. You should see these files directly:

- `streamlit_app.py`
- `finance.py`
- `requirements.txt`
- `README.md`
- `DEPLOY.md`
- `test_finance.py`

Do **not** upload the zip file itself to GitHub. Upload the files inside it.

## 2. Create a GitHub repository

1. Sign in to GitHub.
2. Click **New repository**.
3. Name it, for example, `small-business-break-even-analysis`.
4. Keep it **Public** for the simplest Streamlit Community Cloud deployment.
5. Click **Create repository**.

## 3. Upload the files to GitHub

1. In the new repository, click **uploading an existing file**.
2. Drag in all the unzipped project files.
3. Confirm that `streamlit_app.py` appears directly in the repository file list.
4. If you only see one folder containing everything, the upload shape is wrong. Remove it and upload the **contents**, not the folder.
5. Click **Commit changes**.

Your GitHub repository root should show `streamlit_app.py`, `finance.py`, and `requirements.txt` side by side.

## 4. Create the Streamlit app

1. Go to Streamlit Community Cloud: <https://share.streamlit.io/>
2. Sign in with GitHub.
3. Click **Create app**.
4. Choose **Deploy a public app from GitHub**.
5. Select your repository.
6. Select branch: `main`.
7. Set **Main file path** to exactly:

```text
streamlit_app.py
```

8. Choose an app URL name if Streamlit asks for one.
9. Click **Deploy**.

## 5. Check the live app

Wait for Streamlit to finish installing the packages from `requirements.txt`. Then check:

- the Home page opens;
- the Calculator shows the bakery example;
- break-even is **1,264 items**;
- monthly profit is **Rs. 102,000**;
- Dashboard, Charts, Case study, Mathematical analysis, and Insights all open from the sidebar.

## If the app is blank or shows an error

1. Open the app settings in Streamlit Community Cloud.
2. Confirm the main file path is exactly `streamlit_app.py` — not `finance.py` and not a folder path.
3. Confirm `requirements.txt` is in the GitHub repository root.
4. Confirm `finance.py` is also in the repository root, beside `streamlit_app.py`.
5. Reboot the app from Streamlit's app menu.

## Updating later

Edit or replace the files in GitHub and commit the change. Streamlit Community Cloud will redeploy the app automatically. If it does not, reboot the app from its Streamlit menu.
