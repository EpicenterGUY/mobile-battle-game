"use strict";
// Input policy helpers extracted unchanged from B297; event ownership remains in the engine.
function physicalKey(e) { if (e.code === 'Space' || e.key === ' ')
    return 'space'; if (/^Key[A-Z]$/.test(e.code || ''))
    return e.code.slice(3).toLowerCase(); if (/^Digit[0-9]$/.test(e.code || ''))
    return e.code.slice(5); return String(e.key || '').toLowerCase(); }
function b126eAcceptKey(repeat, held) { return !repeat || held; }
function b126eCanResume(hidden) { return hidden.length > 0 && hidden.every(v => v === true); }
function b66h4ResizeChanged(old, w, h) { return old.w !== w || old.h !== h; }
function b66MoveDirection(x, y, left, right, prev) {
    const pad = 10, inside = (r) => x >= r.left - pad && x <= r.right + pad && y >= r.top - pad && y <= r.bottom + pad;
    const l = inside(left), r = inside(right), lc = (left.left + left.right) / 2, rc = (right.left + right.right) / 2, mid = (lc + rc) / 2;
    const sameRow = Math.abs((left.top + left.bottom - right.top - right.bottom) / 2) <= Math.min(left.bottom - left.top, right.bottom - right.top) * .5, bridge = sameRow && Math.abs(lc - rc) <= Math.max(left.right - left.left, right.right - right.left) * 2.2 && x >= Math.min(lc, rc) && x <= Math.max(lc, rc) && y >= Math.max(left.top, right.top) - pad && y <= Math.min(left.bottom, right.bottom) + pad;
    if (!l && !r && !bridge)
        return null;
    if (!bridge && l !== r)
        return l ? 'a' : 'd';
    return Math.abs(x - mid) < 5 && prev ? prev : (x < mid) === (lc < rc) ? 'a' : 'd';
}
// Movement ownership transitions; the engine still owns state, event registration and feedback.
function breachReleaseMove(id, pointers, keyboard, held) {
    const v = pointers.get(id);
    if (!v)
        return false;
    pointers.delete(id);
    if (!keyboard.has(v.k) && ![...pointers.values()].some(x => x.k === v.k))
        held.delete(v.k);
    return true;
}
function breachSetMove(id, k, el, pointers, keyboard, held, nextOrder) {
    const old = pointers.get(id);
    if (old?.k === k)
        return false;
    pointers.delete(id);
    if (k)
        pointers.set(id, { k, el, order: nextOrder() });
    else if (old)
        pointers.set(id, { k: null, el: old.el, order: 0 });
    if (old?.k && !keyboard.has(old.k) && ![...pointers.values()].some(v => v.k === old.k))
        held.delete(old.k);
    if (k)
        held.add(k);
    return true;
}
// Keyboard and input-owner cleanup; scalar state, aim cancellation, feedback and actual capture release stay in the engine.
function breachReleaseKeyboard(k, keyboardHeld, keyboardMoveOrder, movePointers, keys) { keyboardHeld.delete(k); keyboardMoveOrder.delete(k); if (![...movePointers.values()].some(v => v.k === k))
    keys.delete(k); }
function breachClearInputOwners(movePointers, firePointer, fireOwner, keyboardHeld, keyboardMoveOrder, actionPointers) { const captures = [...movePointers.entries()].map(([id, v]) => [id, v.el]); if (firePointer !== null && fireOwner)
    captures.push([firePointer, fireOwner]); movePointers.clear(); keyboardHeld.clear(); keyboardMoveOrder.clear(); for (const [id, v] of actionPointers) {
    captures.push([id, v.el]);
    v.el.classList.remove('held');
} actionPointers.clear(); return captures; }
