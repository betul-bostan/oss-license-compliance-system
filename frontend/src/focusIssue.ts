export function focusIssue(form: HTMLFormElement | null, busy: boolean, name?: string) {
  if (busy || !form || !name) return
  const field = form.elements.namedItem(name)
  if (field && 'matches' in field && 'focus' in field && typeof field.focus === 'function' && !field.matches(':disabled')) field.focus()
}
