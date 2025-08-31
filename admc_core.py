def update_modules():
    import requests, os

    # ここを自分のGitHub Raw URLに書き換える！
    # 例: repo_url = "https://raw.githubusercontent.com/yourname/ADMC/main/modules_list.json"
    repo_url = "https://raw.githubusercontent.com/YOUR_GITHUB_USER/ADMC/main/modules_list.json"

    print(f"[*] モジュールリストを取得中: {repo_url}")

    try:
        # modules_list.json を取得
        r = requests.get(repo_url)
        r.raise_for_status()
        modules = r.json()

        # modules ディレクトリが無ければ作成
        if not os.path.exists("modules"):
            os.makedirs("modules")

        # 各モジュールをダウンロード
        for m_url in modules:
            fname = m_url.split("/")[-1]
            print(f"[*] {fname} をダウンロード中...")
            try:
                r_mod = requests.get(m_url)
                r_mod.raise_for_status()
                with open(os.path.join("modules", fname), "wb") as f:
                    f.write(r_mod.content)
                print(f"[+] {fname} を保存しました。")
            except Exception as e:
                print(f"[!] {fname} の取得に失敗: {e}")

        print("[*] モジュール更新完了。")

    except Exception as e:
        print(f"[!] モジュールリスト取得失敗: {e}")
