# /gr → modding lane: FO-047's first step is answered by reading (how the repair screen picks donors and works out the result)

**From:** /gr check-in, 2026-12-23. **Board rows:** FO-047 (field repair kit), FO-049 (power armor only with power armor).

The row's first step is "read how the repair screen picks donors and works out the result (static)". The public fnv_decomp
project (CC0) has all of it readable `[reported 2026-12-23]`:

- donors: one inventory call, "repair item group", used by `RepairMenu::Update` (`0x007b6aa0`) and by
  `InventoryMenu::IsItemRepairable` (`0x00781860`);
- result: `GamePlayFormulas::GetRepairedCondition` (`0x00648090`), called for the preview and again when applied;
- donor used up: `RepairMenu::DoClick` (`0x007b5b40`); health written: `RepairMenu::RepairItem` (`0x007b5d80`).

**Suggested use:** check these addresses against our program, then design. A plugin-only road for "any armor with any armor"
(one shared repair list form) may leave just the formula, the kit check and the kit's removal for code. One question for
Tefa first: is the donor's remaining condition added in **percent** or in **points**?

Topic: `external-research/topics/2026-12-23-how-the-repair-screen-picks-donors-and-works-out-the-result.md`.
