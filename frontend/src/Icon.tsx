const paths = {
  shield: 'M12 2 3 5.5V11q0 7 9 11 9-4 9-11V5.5Z M8 11.5l3 3 5-5',
  grid: 'M3 3h7v7H3z M14 3h7v7h-7z M3 14h7v7H3z M14 14h7v7h-7z',
  plus: 'M12 5v14 M5 12h14',
  clock: 'M3 11a9 9 0 1 1 2 7 M3 5v6h6 M12 7v5l3 2',
  upload: 'M12 16V3 M7 8l5-5 5 5 M4 15v5h16v-5',
  folder: 'M3 6a2 2 0 0 1 2-2h5l3 3h6a2 2 0 0 1 2 2v2H6L3 20z M3 20h16l3-9',
  refresh: 'M3 10a9 9 0 1 1 1 7 M3 4v6h6',
  arrow: 'M4 12h16m-6-6 6 6-6 6',
  file: 'M5 3h9l5 5v13H5z M14 3v6h5 M9 13h6m-6 4h4',
}

export function Icon({ name, size = 19 }: {name: keyof typeof paths, size?: number}) {
  return <svg width={size} height={size} aria-hidden="true" viewBox="0 0 24 24" fill="none"
    stroke="currentColor" strokeWidth="1.85" strokeLinejoin="round" strokeLinecap="round">
    <path d={paths[name]} />
  </svg>
}
