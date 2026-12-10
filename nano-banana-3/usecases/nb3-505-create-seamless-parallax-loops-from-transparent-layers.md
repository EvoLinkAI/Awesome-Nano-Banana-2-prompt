<a id="case-505"></a>
### Case 505: [Create seamless parallax loops from transparent layers](https://x.com/studio_yebisu/status/2131104177816469835) (by [@studio_yebisu](https://x.com/studio_yebisu))

[Back to Gallery](../README.md#case-505)

**The creator turns one illustration into a 15-second parallax loop. Nano Banana 3 supplies separate transparent scene and effect layers and makes a local correction to fingers; a downstream renderer composites and moves the planes. The exact workflow prompt is published with four output videos.**

Type: Tutorial | Date: 2026-12-11

[Watch full video 1](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-1.mp4)

<a href="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-1.mp4"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/poster-1.jpg" alt="Create seamless parallax loops from transparent layers"></a>

[Watch full video 2](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-2.mp4)

<a href="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-2.mp4"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/poster-2.jpg" alt="Create seamless parallax loops from transparent layers"></a>

[Watch full video 3](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-3.mp4)

<a href="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-3.mp4"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/poster-3.jpg" alt="Create seamless parallax loops from transparent layers"></a>

[Watch full video 4](https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-4.mp4)

<a href="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/video-4.mp4"><img src="https://pub-62cf7640cd0f4066b60933bd2e9b85ef.r2.dev/github-repo-media/awesome-nano-banana-3-prompt-library/nano-banana-3/2026-12-11/2131104177816469835/poster-4.jpg" alt="Create seamless parallax loops from transparent layers"></a>

## Prompt

```
添付した1枚のイラスト画像を、奥行きのある「15秒・60fps のシームレスループ 2.5D パララックス動画（MP4）」に仕上げてください。
※ Antigravity（または T3 Code 上の Antigravity）で外部リポジトリを使わず完結させてください。

【カスタマイズ（空欄・おまかせ可）】
- 動画の尺・FPS：15秒 / 60fps（シームレスループ）
- 動かしたいエフェクト：おまかせ（絵柄に合うものを選定。例：舞い散る紅葉／金の光の粒／螺旋に昇る水泡／舞う雪の結晶など）
- カメラの動き：ややキビキビと立体感が出るテンポ（酔わない範囲でしっかり視差を出す）
- 手・指の修正：あり（キャラの手に指の本数ミスや崩れがあれば自然に5本指へ修復）

【実行手順と品質ルール】

1. 作業フォルダとレンダラーの準備（外部リポジトリ不要）
- 作業用ディレクトリ（layers/, qa/, output/）を作成する。
- Python（NumPy / Pillow / OpenCV、PyTorch CUDA が使えれば自動利用し無ければ省メモリCPUへフォールバック）＋ ffmpeg（libx264）で 2.5D パララックス動画を描画するレンダラースクリプトを自作して使用する。
- レンダラーの必須仕様：
  - 各レイヤーを 3D 平面（奥行き z、焦点距離 f=1400 相当、基準ズーム base_zoom=1.15〜1.16）に配置し、カメラの平行移動 (cam_x, cam_y, cam_z) と回転 (yaw, pitch) から 3×3 透視投影ホモグラフィ行列を計算して奥から手前へ合成する（単なる2D平行移動ではなく真の3Dパース変化にする）。
  - レイヤーは縮小せず元の解像度のままサンプリングする。
  - 各レイヤーごとに以下を指定できる JSON 設定駆動にする：z、微振動（bob_x/y, rot_deg, rot_pivot, alpha_pulse）、循環スクロール（wrap: true＋外周3px循環パディングによるシームレス折り返し、scroll_cycles_x/y）、楕円軌道（orbit_rx/ry/freq）、反転（flip_x/y）、倍率（scale）、不透明度（opacity）、合成モード（alpha / screen / add）、軽いビネット。

2. 画像分析と深度レイヤー設計（4〜5層）
- 添付画像を観察し、奥から手前へ以下の層に分解設計する（Zの目安）：
  - L1（z≈2400〜2600）：遠景（空・遠山・背景空間。手前要素をすべて消してインペイント補完した完全不透明画像、背景のみ軽くガウスぼかし可）
  - L2（z≈1600〜1800）：中景（建築・鳥居・遺跡・背景小物）
  - L3（z≈950〜1050）：メインキャラクター（必要なら背後装飾を別層に分離）
  - L4（z≈580〜640）：最前景（額縁的な草花・装飾・ボケ小物）
- 反射・光源・地面の接地・キャラの輪郭破綻が起きやすい箇所を事前に把握して層を切る。

3. レイヤー分離とエフェクト素材の生成（Nano Banana 3 / image-generator）
- 503エラーやレート制限を避けるため、画像生成は「1枚ずつ順次・1発生成（不要な2回目のリファイン連打をしない）」で安定実行する。
- L2以降の分離レイヤーおよびエフェクト（FX）レイヤーは、グリーンスクリーン等の単色背景フォールバックを使わず、100%純粋な透明アルファ背景（ネイティブ4ch RGBA PNG）を厳密に要求する。
- 生成ごとに mode == "RGBA" と透明率、背景残りやキャラ混入がないかを数値＋目視で確認し、全レイヤーを元画像に重ねた整合確認シートで位置ズレがないかチェックする。

4. キャラクターの手・指のチェックと部分修復（必要な場合）
- キャラレイヤーの手周辺を拡大して指の本数・形を点検する。
- 6本指・4本指・癒着などの破綻がある手だけ、手首〜持ち物を含む正方形クロップを切り出して修復する。
- 重要：キャラ全体を再生成すると背景との位置がズレるため、修復パッチを位相相関でサブピクセル位置合わせし、手・指領域だけをソフトフェザーマスクで元のキャラレイヤーへ部分合成する（透過境界に接する手はRGBとアルファの両方、服の内側の手はRGBのみ合成して穴あきを防ぐ）。
- 修復前後の拡大比較シートを作り、全手が自然な5本指かつ継ぎ目ゼロであることを目視確認する。

5. エフェクト（FX）の密度・シームレス調整
- テーマに合う透過RGBAのFXレイヤー（中景用・近景アクセント用）を生成し、キャラの背後（z≈1400〜1500）と手前（z≈460〜820）に立体配置する。
- 見栄えを損ねるNGを徹底回避する：
  - 画面を覆い尽くす大きな丸ボケ玉や、キャラの顔・胸元を塞ぐ巨大要素は使わない（邪魔な巨大要素や端で切れた葉・泡は連結成分処理で除外する）。
  - 要素が多すぎてうるさい場合は、連結成分の間引き・レイヤー数削減（2層〜軽めの3層）・不透明度調整で「主役がはっきり映える上品な密度」に抑える。
  - 無限スクロールさせるFX層は、外周10px程度に柔らかいコサインフェザーをかけて画面端の継ぎ目を完全に消す。

6. 15秒・60fps 動画のレンダリング
- 出力仕様：元画像比率に合わせた高画質（9:16なら 1080×1920）、60fps、15.0秒（900フレーム）、H.264 (yuv420p, crf 16, +faststart)。
- カメラ移動とFX移動はすべて整数周期（例：カメラ freq_x=3, freq_y=4, freq_z=2、FXの scroll_cycles_x/y や orbit_freq も整数）で実装し、15秒の終わりから最初へ継ぎ目なく無限ループさせる。
- 合成モードは光・泡・雪などの発光・半透明系は screen、紅葉や花びらなど実体物は alpha を使う。

7. 最終QAと納品
- 動画から等間隔の6フレーム比較シート（0.0s〜12.5s）を書き出して目視確認し、エフェクト過多・視認性低下・端シーム・透過フリンジがあれば調整して再出力する。
- ffprobe でコーデック・解像度・60fps・900フレーム・15.0秒を検証し、最終MP4のパスと簡易レポート（採用したレイヤー構成・修正箇所・検証結果）を報告してください。
```
