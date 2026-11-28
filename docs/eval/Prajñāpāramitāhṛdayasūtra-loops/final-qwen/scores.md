# Objective scores (kavi eval against the reference translation)

| text | chrF | word F1 | convention findings | glossary terms as in the reference |
| --- | --- | --- | --- | --- |
| Stage 1 (frozen) | 65.6 | 71.6 | 4 | 4/4 |
| Stage 3 pass 0 (Stage 1's own words for each sentence: the starting text) | 65.6 | 71.6 | 4 | 4/4 |
| Stage 3 pass 1 (with the pass's edits, before the judge) | 66.4 | 72.9 | 4 | 4/4 |
| Stage 3 pass 1 (after the judge) | 66.4 | 72.4 | 4 | 4/4 |
| Stage 3 pass 2 (with the pass's edits, before the judge) | 66.7 | 73.0 | 4 | 4/4 |
| Stage 3 pass 2 (after the judge) | 66.4 | 72.4 | 4 | 4/4 |
| Stage 3 final (after the conventions) | 56.3 | 64.4 | 2 | 3/4 |

## Stage 1 (frozen)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 65.6 |
| word F1 (0–100) | 71.6 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 44.6 |
| 2 | 44.4 |
| 3 | 100.0 |
| 4 | 63.8 |
| 5 | 86.7 |
| 6 | 87.6 |
| 7 | 63.0 |
| 8 | 73.5 |
| 9 | 62.3 |
| 10 | 73.9 |
| 11 | 57.0 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 0 (Stage 1's own words for each sentence: the starting text)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 65.6 |
| word F1 (0–100) | 71.6 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 44.6 |
| 2 | 44.6 |
| 3 | 100.0 |
| 4 | 63.8 |
| 5 | 86.7 |
| 6 | 87.6 |
| 7 | 63.0 |
| 8 | 73.5 |
| 9 | 62.3 |
| 10 | 73.9 |
| 11 | 57.0 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 1 (with the pass's edits, before the judge)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 66.4 |
| word F1 (0–100) | 72.9 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 44.6 |
| 2 | 44.6 |
| 3 | 100.0 |
| 4 | 74.1 |
| 5 | 86.7 |
| 6 | 87.6 |
| 7 | 64.2 |
| 8 | 73.5 |
| 9 | 62.3 |
| 10 | 68.6 |
| 11 | 57.0 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 1 (after the judge)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 66.4 |
| word F1 (0–100) | 72.4 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 44.6 |
| 2 | 44.6 |
| 3 | 100.0 |
| 4 | 72.2 |
| 5 | 86.7 |
| 6 | 87.6 |
| 7 | 64.4 |
| 8 | 73.5 |
| 9 | 62.3 |
| 10 | 73.9 |
| 11 | 57.0 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 2 (with the pass's edits, before the judge)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 66.7 |
| word F1 (0–100) | 73.0 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 44.6 |
| 2 | 44.6 |
| 3 | 100.0 |
| 4 | 74.1 |
| 5 | 86.7 |
| 6 | 87.6 |
| 7 | 64.2 |
| 8 | 73.5 |
| 9 | 62.3 |
| 10 | 73.9 |
| 11 | 57.0 |

Convention findings:
- [5] 'rūpaṃ': technical term rendered as plain 'form' — write `rūpaṃ` (form) on first use
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term rendered as plain 'feeling' — write `vedanā` (feeling) on first use
- [8] 'jarāmaraṇaṃ': technical term rendered as plain 'ageing and death' — write `jarāmaraṇaṃ` (ageing and death) on first use
```

## Stage 3 pass 2 (after the judge)

```
| metric | value |
| --- | --- |
| chrF (0–100) | 66.4 |
| word F1 (0–100) | 72.4 |
| convention findings left | 4 |
| glossary terms rendered as in the reference | 4/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 44.6 |
| 2 | 44.6 |
| 3 | 100.0 |
| 4 | 72.2 |
| 5 | 86.7 |
| 6 | 87.6 |
| 7 | 64.4 |
| 8 | 73.5 |
| 9 | 62.3 |
| 10 | 73.9 |
| 11 | 57.0 |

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
| chrF (0–100) | 56.3 |
| word F1 (0–100) | 64.4 |
| convention findings left | 2 |
| glossary terms rendered as in the reference | 3/4 |

| paragraph | chrF |
| --- | --- |
| 1 | 40.6 |
| 2 | 44.6 |
| 3 | 74.3 |
| 4 | 61.5 |
| 5 | 48.1 |
| 6 | 62.9 |
| 7 | 49.2 |
| 8 | 66.5 |
| 9 | 50.4 |
| 10 | 64.1 |
| 11 | 57.0 |

Convention findings:
- [7] 'vimalā': an honorific (stainless one) does not appear untranslated — put 'Vimalā' in place of whatever English stands for it
- [7] 'vedanā': technical term left bare — write `vedanā` (feeling)
```
