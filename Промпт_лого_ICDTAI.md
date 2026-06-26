# Промпт для генерации логотипа ICDTAI (v3 — направление варианта 15)

_На основе демо 22 июня + цветового аудита (WCAG 2.1) от 23 июня._
_Лид-направление: **вариант 15** — градиент по всем буквам + боковой мотив печатной платы._

---

## Главная идея (что берём из 15)

- **Градиент течёт по всем буквам «ICDTAI»** слева направо: холодный синий → тёплый акцент.
- По бокам — **мотив печатной платы**: тонкие дорожки с узлами-точками (связь / технологичность).
- «AI» естественно выделяется тёплым концом градиента → требование «чтобы не читалось тай» решается само.

---

## Точные цвета (роли, из аудита)

| Элемент | Цвет | Контраст на белом |
|---|---|---|
| Градиент по буквам «ICDTAI» | `#2563EB` → `#4F46E5` → `#7C3AED` → `#C2410C` | 5.2–5.7:1 ✓ AA |
| Сабтайтл под лого | `#46557A` | ✓ |
| Дорожки-схема по бокам | те же тона ядра + тёплый акцент | — |
| Фон | `#F6F8FF` или белый | — |

⚠️ Хвост градиента **углубить до `#C2410C`** (тёмный коралл), а не оставлять яркий розово-красный `#FF7A59` — он на белом проваливает WCAG (2.57:1). Тёплый акцент остаётся ярким, но читаемым.

---

## Как подавать референсы

> Use **reference #15 as the primary base** — its left-to-right gradient across the letters and the side circuit-board (linked-nodes) motif.
> From **#10**, keep the clean wordmark structure and one-line subtitle layout.
> Deepen the warm tail of the gradient to dark coral `#C2410C` so "AI" stays readable on white.

По-русски: «15 — основной: градиент по буквам + дорожки печатной платы по бокам. Структуру и компоновку взять чистую как в 10. Тёплый хвост градиента сделать темнее (#C2410C), чтобы AI читался».

---

## Параметры (чек-лист)

- **Тип:** wordmark «ICDTAI» + сабтайтл в одну строку.
- **Шрифт:** жирный, скруглённый геометрический sans-serif, ровные буквы.
- **Градиент по буквам:** синий `#2563EB` → индиго `#4F46E5` → фиолетовый `#7C3AED` → тёплый акцент `#C2410C` (плавно слева направо).
- **«AI»:** попадает на тёплый конец градиента + лёгкий доп. пробел перед «AI».
- **Боковой мотив:** дорожки печатной платы / соединённые узлы-точки, симметрично слева и справа, в тон градиента; плоский вектор, **НЕ 3D**.
- **Сабтайтл:** `International Consortium for Digital Transformation and AI`, цвет `#46557A`, в одну строку.
- **Фон:** светлый `#F6F8FF` / белый, воздушный.
- **Стиль:** flat vector, минимализм, премиально, институционально. **Без 3D, глянца, фасок, теней.**

---

## Готовый промпт (EN — для Ideogram / генератора)

```
A modern, professional wordmark logo for "ICDTAI", an international consortium
for digital transformation and AI. Bold, rounded geometric sans-serif lettering,
even and balanced, all caps.

A smooth left-to-right gradient flows across all the letters "ICDTAI": from blue
#2563EB through indigo #4F46E5 and purple #7C3AED into a warm dark-coral accent
#C2410C at the end, so the letters "AI" sit on the warm end and read clearly as
"AI" (not "tai").

On both sides of the wordmark, symmetrical printed-circuit-board motifs — thin
traces with small connection nodes/dots — suggesting technology and
connectivity, colored to match the gradient (cool on the left, warm on the
right). Flat vector, not 3D.

Below the wordmark, a small one-line tagline in muted slate-blue #46557A:
"International Consortium for Digital Transformation and AI".

Light, airy composition on a very light background #F6F8FF. Flat vector style,
minimal, premium, institutional — one cool analogous core (blue-indigo-purple)
plus one warm complementary accent, in the spirit of PMI / Stripe / Linear.

Negative: bright coral #FF7A59 on text or letters, 3D, glossy, bevel, drop
shadow, photorealism, busy background, cartoonish letters, neon.
```

## Готовый промпт (RU)

```
Современный профессиональный текстовый логотип (wordmark) «ICDTAI» —
международный консорциум по цифровой трансформации и AI. Жирный скруглённый
геометрический гротеск, ровные буквы, капс.

Плавный градиент слева направо по всем буквам «ICDTAI»: синий #2563EB →
индиго #4F46E5 → фиолетовый #7C3AED → тёплый тёмный коралл #C2410C в конце,
так что буквы «AI» попадают на тёплый край и читаются как «AI», а не «тай».

По обеим сторонам — симметричный мотив печатной платы: тонкие дорожки с
узлами-точками, намёк на технологии и связность, в тон градиента (холодный
слева, тёплый справа). Плоский вектор, не 3D.

Под лого — мелкий сабтайтл в одну строку, цвет #46557A:
«International Consortium for Digital Transformation and AI».

Светлая воздушная композиция на очень светлом фоне #F6F8FF. Плоский вектор,
минимализм, премиально, институционально — холодное ядро
(синий-индиго-фиолетовый) + тёплый комплементарный акцент,
в духе PMI / Stripe / Linear.

Исключить: яркий коралл #FF7A59 в буквах/тексте, 3D, глянец, фаски, тени,
фотореализм, перегруженный фон, мультяшные буквы, неон.
```

---

## Пример (собранный бриф целиком)

> **Wordmark «ICDTAI»**, lead direction = ref #15.
> **Gradient across all letters:** `#2563EB → #4F46E5 → #7C3AED → #C2410C` (cool→warm, L→R).
> **«AI»** lands on the warm end (`#C2410C`) → reads as «AI», not «tai».
> **Sides:** symmetrical PCB-trace + nodes motif (connectivity), matching gradient, flat vector.
> **Tagline (one line, `#46557A`):** International Consortium for Digital Transformation and AI.
> **Background:** light `#F6F8FF`/white. **Style:** flat, minimal, institutional. **No 3D / gloss / shadows. No bright `#FF7A59` on letters.**
