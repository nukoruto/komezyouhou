import subprocess
import os

def run_openssl(args, input_data=None):
        """OpenSSLコマンド実行用ヘルパー"""
            try:
                        result = subprocess.run(
                                        args, input=input_data, capture_output=True, text=True, check=True
                        )
                                return result.stdout
                                    except FileNotFoundError:
                                                print("エラー: 'openssl' コマンドが見つかりません。Git Bash等を使用してください。")
                                                        exit()
                                                            except subprocess.CalledProcessError as e:
                                                                        print(f"コマンドエラー: {e.stderr}")
                                                                                return ""

                                                                                def run_exp2():
                                                                                        print("=== 実験(2) OpenSSLによる鍵生成と暗号化 ===")
                                                                                            
                                                                                                target_text = input("暗号化する半角4文字 (例: TEST): ")
                                                                                                    if not target_text: target_text = "TEST"

                                                                                                        # -[span_2](start_span)-- (2-1) 秘密鍵生成 ---[span_2](end_span)
                                                                                                            print("\n[処理中] 秘密鍵(private.key)生成...")
                                                                                                                run_openssl(["openssl", "genrsa", "-out", "private.key", "2048"])
                                                                                                                    
                                                                                                                        # 鍵情報表示 (レポート記録用)
                                                                                                                            print("\n[レポート(2-1) 記録用] 秘密鍵情報")
                                                                                                                                info = run_openssl(["openssl", "rsa", "-text", "-in", "private.key"])
                                                                                                                                    print(info[:800] + "\n... (省略) ...") # 長すぎるため冒頭のみ表示

                                                                                                                                        # -[span_3](start_span)-- (2-2) 公開鍵抽出 ---[span_3](end_span)
                                                                                                                                            print("\n[処理中] 公開鍵(public.key)抽出...")
                                                                                                                                                run_openssl(["openssl", "rsa", "-in", "private.key", "-out", "public.key", "-pubout"])
                                                                                                                                                    
                                                                                                                                                        # 公開鍵情報表示
                                                                                                                                                            print("\n[確認] 公開鍵情報")
                                                                                                                                                                pub_info = run_openssl(["openssl", "rsa", "-text", "-pubin", "-in", "public.key"])
                                                                                                                                                                    print(pub_info)

                                                                                                                                                                        # -[span_4](start_span)-- (2-3) 暗号化 ---[span_4](end_span)
                                                                                                                                                                            print(f"\n[処理中] '{target_text}' を暗号化して message.dat 作成...")
                                                                                                                                                                                # Windows対応: echo | openssl ではなく input引数を使用
                                                                                                                                                                                    try:
                                                                                                                                                                                                # 暗号化はバイナリ出力のため subprocess.run を直接使用
                                                                                                                                                                                                        subprocess.run(
                                                                                                                                                                                                                        ["openssl", "rsautl", "-encrypt", "-pubin", "-inkey", "public.key", "-out", "message.dat"],
                                                                                                                                                                                                                                    input=target_text.encode('ascii'), check=True
                                                                                                                                                                                                        )
                                                                                                                                                                                                                
                                                                                                                                                                                                                        # ファイルサイズ確認 (2048bit = 256byteになるはず)
                                                                                                                                                                                                                                size = os.path.getsize("message.dat")
                                                                                                                                                                                                                                        print(f"[レポート(2-3) 記録用] message.dat サイズ: {size} bytes ({size*8} bit)")
                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                    except Exception as e:
                                                                                                                                                                                                                                                                print(f"暗号化失敗: {e}")

                                                                                                                                                                                                                                                                    # -[span_5](start_span)-- (2-3) 復号 ---[span_5](end_span)
                                                                                                                                                                                                                                                                        print("\n[処理中] message.dat を復号...")
                                                                                                                                                                                                                                                                            decrypted = run_openssl(["openssl", "rsautl", "-decrypt", "-in", "message.dat", "-inkey", "private.key"])
                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                                                    print("[レポート(2-3) 記録用]")
                                                                                                                                                                                                                                                                                        print(f"復号結果: {decrypted}")

                                                                                                                                                                                                                                                                                        if __name__ == "__main__":
                                                                                                                                                                                                                                                                                                run_exp2()
                                                                                                                                                                                                                                                                                                
                                                                                                                                                                                                        )
                        )