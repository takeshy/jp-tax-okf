# 計算の実行手順

このファイルは概念ではありません（frontmatter がないため）。計算（`type: Attested Computation`）の executor が指す実行手順です。

1. 計算の概念ファイルの `parameters` に合わせて、値だけを JSON で用意する。計算のコードは書き換えない。
2. バンドルのルートで実行する。

   ```sh
   python3 references/computations/run.py <計算名> '<params の JSON>'
   ```

3. 出力された受領証（`computation`, `code_sha256`, `params`, `result`）をそのまま返す。
4. 利用側は `references/attesters/recompute.py` に受領証を渡し、`ok` が true のときだけ値を表示する。
