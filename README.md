# PyTorch Model Refactor

## 概要

人工知能応用特論Ⅰの期末課題として、PyTorch公式チュートリアルのニューラルネットワークのコードを改善した。

## 変更元

PyTorch公式チュートリアル：Build the Neural Network

https://docs.pytorch.org/tutorials/beginner/basics/buildmodel_tutorial.html

## 改善内容

- uvによるPython環境と依存関係の管理
- 型ヒントの追加
- Ruffによるコードチェックと自動整形
- pytestによる出力形状と出力値の自動テスト
- モデルとテストコードのディレクトリの分離

## 実行方法

環境構築：`uv sync`

テストの実行：`uv run pytest`

コードチェック：`uv run ruff check`

## テスト結果

4件のテストがすべて成功した。

## ライセンス

元コードのライセンスについてはLICENSEを参照。