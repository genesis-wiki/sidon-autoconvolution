# Fair dice, uneven odds / 公平的骰子，偏心的游戏

**ORIGIN Research · 0x00 · Xue Kang**

[Interactive research story / 互动研究手记](https://genesis-wiki.github.io/sidon-autoconvolution/) · [Paper (PDF)](two-windows.pdf) · [Data and checking instructions](research-data.zip) · [Paper source](01-arxiv-source.zip)

The full interactive story is in Chinese; English, Japanese, Korean and Russian overviews are available on the site.

## 中文

两颗公平骰子的点数之和，为什么会让 7 比 12 容易出现六倍？这篇互动手记从这个例子出发，介绍 Sidon 自卷积问题。论文给出一个 524,288 格构造，其上界小于 1.502664611739461674，并研究两类受限制的修改为何无法追平它。移动分界时，换窗方法能排除的情况从 220 增至 395；另一种论证增加至 396。这是证明范围的变化，不是分数再次改善，也不是整个问题的下界。

## English

Why is a sum of seven six times as likely as twelve when two fair dice are rolled? The interactive story uses this example to introduce the Sidon autoconvolution problem. The manuscript gives a 524,288-cell construction with an upper bound below 1.502664611739461674 and studies why two restricted families of modifications cannot match it. As the cutoff moves, a revised window rule excludes 395 cases rather than 220; a separate argument adds one more, for 396. This extends the proof's scope, not the score, and is not a global lower bound.

## 日本語

公平なサイコロ二つの和で、なぜ 7 は 12 の 6 倍出やすいのでしょうか。この例から Sidon 自己畳み込みの問題を紹介します。論文は 524,288 区間の構成による 1.502664611739461674 未満の上界を示し、二つの制限付き変更がその値に追いつけない理由を調べます。分割位置について窓の選び方を変えると、除外できる場合は 220 から 395 に増え、別の議論で 396 になります。これは証明範囲の拡大であり、構成の値の再改善や問題全体の下界ではありません。

## 한국어

공정한 주사위 두 개의 합에서 왜 7은 12보다 여섯 배 더 자주 나올까요? 이 예시에서 출발해 Sidon 자기합성곱 문제를 소개합니다. 논문은 524,288개 구간의 구성으로 1.502664611739461674보다 작은 상계를 제시하고, 제한된 두 가지 수정 방식이 그 값에 도달하지 못하는 이유를 살펴봅니다. 경계를 바꿀 때 창 선택법으로 제외할 수 있는 경우는 220개에서 395개로 늘고, 별도 논증으로 396개가 됩니다. 이는 증명 범위의 확장이지 구성 값의 추가 개선이나 문제 전체의 하계가 아닙니다.

## Русский

Почему при броске двух честных костей сумма 7 выпадает в шесть раз чаще, чем 12? На этом примере интерактивный рассказ знакомит с задачей о самосвёртке Сидона. В статье представлена конструкция из 524 288 ячеек, дающая верхнюю границу меньше 1.502664611739461674, и исследуются два ограниченных семейства изменений, которые не достигают этого значения. При изменении границы раздела новое правило выбора окон исключает 395 случаев вместо 220; отдельный аргумент добавляет ещё один, всего 396. Это расширение области доказательства, а не новое улучшение значения и не нижняя граница всей задачи.

## Provenance and status / 来源与状态

- The supplied arrays are derivatives of BalAlperen's public construction, which itself follows earlier work. The archives retain the upstream notices, licenses and description of changes.
- The paper describes how GPT-family tools, Claude Fable 5.2 and other AI tools were used. Computational and non-author checks are not external human peer review.
- As of 16 December 2026, this is a research manuscript, not an announced arXiv preprint. No world-record or global-optimality claim is made.
- This repository contains the manuscript, research data, verification instructions and public research story. It does not contain the ORIGIN product source code.
