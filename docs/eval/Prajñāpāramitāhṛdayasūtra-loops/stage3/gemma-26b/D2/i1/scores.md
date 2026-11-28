# Objective scores (kavi eval against the reference translation)

| text | chrF | word F1 | convention findings | glossary terms as in the reference |
| --- | --- | --- | --- | --- |
| Stage 1 (frozen) | 63.6 | 71.9 | 6 | 0/4 |
| Stage 3 pass 0 (the draft) | 65.3 | 71.8 | 4 | 4/4 |
| Stage 3 pass 1 | 65.4 | 71.6 | 4 | 4/4 |
| Stage 3 pass 2 | 65.3 | 71.4 | 4 | 4/4 |
| Stage 3 final (after the conventions) | 54.8 | 62.6 | 2 | 3/4 |

## Stage 1 (frozen)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 63.6 |
| word F1 (0–100) | 71.9 |
| convention findings left | 6 |
| glossary terms rendered as in the reference | 0/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 63.1 |
| 2 | 8.3 |
| 3 | 13.2 |
| 4 | 19.7 |
| 5 | 8.4 |
| 6 | 38.7 |
| 7 | 20.6 |
| 8 | 25.5 |
| 9 | 36.9 |
| 10 | 8.7 |

Convention findings:
- [5] 'rūpaṃ': technical term (form) not shown in the `word` (gloss) form — write it as `rūpaṃ` (form) on its first occurrence, then 'form'
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term (feeling) not shown in the `word` (gloss) form — write it as `vedanā` (feeling) on its first occurrence, then 'feeling'
- [8] 'jarāmaraṇaṃ': technical term (ageing and death) not shown in the `word` (gloss) form — write it as `jarāmaraṇaṃ` (ageing and death) on its first occurrence, then 'ageing and death'
- [10] 'pāragate': an honorific (gone beyond) does not appear untranslated — put 'pāragate' in place of whatever English stands for it
- [10] 'bodhi': technical term (awakening) not shown in the `word` (gloss) form — write it as `bodhi` (awakening) on its first occurrence, then 'awakening'
```

## Stage 3 pass 0 (the draft)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 65.3 |
| word F1 (0–100) | 71.8 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 59.9 |
| 2 | 59.9 |
| 3 | 100.0 |
| 4 | 65.6 |
| 5 | 78.6 |
| 6 | 81.0 |
| 7 | 72.2 |
| 8 | 58.4 |
| 9 | 54.2 |
| 10 | 64.8 |
| 11 | 62.7 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 1

```
| metric | value |
| --- | --- |
| chrF (0–100) | 65.4 |
| word F1 (0–100) | 71.6 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 59.9 |
| 2 | 59.9 |
| 3 | 100.0 |
| 4 | 65.6 |
| 5 | 78.6 |
| 6 | 81.0 |
| 7 | 72.2 |
| 8 | 58.4 |
| 9 | 54.5 |
| 10 | 64.8 |
| 11 | 62.7 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 2

```
| metric | value |
| --- | --- |
| chrF (0–100) | 65.3 |
| word F1 (0–100) | 71.4 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 59.9 |
| 2 | 59.9 |
| 3 | 100.0 |
| 4 | 65.3 |
| 5 | 78.6 |
| 6 | 81.0 |
| 7 | 72.2 |
| 8 | 58.4 |
| 9 | 54.5 |
| 10 | 64.8 |
| 11 | 62.7 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 final (after the conventions)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 54.8 |
| word F1 (0–100) | 62.6 |
| convention findings left | 2 |
| glossary terms rendered as in the reference | 3/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 55.0 |
| 2 | 54.2 |
| 3 | 74.3 |
| 4 | 50.4 |
| 5 | 45.6 |
| 6 | 61.0 |
| 7 | 56.1 |
| 8 | 52.4 |
| 9 | 43.6 |
| 10 | 53.4 |
| 11 | 62.7 |

Convention findings:
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term left bare — write `vedanā` (feeling)
```
