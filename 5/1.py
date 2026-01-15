import struct

def run_exp1():
    print("=== 実験(1) 公開鍵暗号の計算 ===")
        
            # 入力
                text_str = input("好きな半角4文字を入力 (例: KNCT): ")
                    if len(text_str) != 4:
                            print("エラー: 4文字で入力してください")
                                    return

                                        # --- (1-1) 暗号化 ---
                                            # 文字列を数値化
                                                text_bytes = text_str.encode('ascii')
                                                    message = struct.unpack('>I', text_bytes)[0]
                                                        
                                                            # [span_0](start_span)指導書の指定値[span_0](end_span)
                                                                modulus = 3243485389
                                                                    pub_exp = 65537
                                                                        
                                                                            # 暗号化計算: (message ^ e) % n
                                                                                ciphertext = pow(message, pub_exp, modulus)
                                                                                    
                                                                                        print("\n[レポート(1-1) 記録用]")
                                                                                            print(f"変換値(message): {message}")
                                                                                                print(f"暗号化値(ciphertext): {ciphertext}")

                                                                                                    # --- (1-2) 復号 ---
                                                                                                        [span_1](start_span)pri_exp = 2834145457  # 指導書の秘密鍵[span_1](end_span)
                                                                                                            
                                                                                                                # 復号計算: (ciphertext ^ d) % n
                                                                                                                    decrypted_val = pow(ciphertext, pri_exp, modulus)
                                                                                                                        
                                                                                                                            # 数値を文字列に戻す
                                                                                                                                decrypted_bytes = struct.pack('>I', decrypted_val)
                                                                                                                                    decrypted_str = decrypted_bytes.decode('ascii')

                                                                                                                                        print("\n[レポート(1-2) 記録用]")
                                                                                                                                            print(f"復号した文字列: {decrypted_str}")

                                                                                                                                            if __name__ == "__main__":
                                                                                                                                                run_exp1()
                                                                                                                                                