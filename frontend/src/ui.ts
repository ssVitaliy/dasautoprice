export const ui = {
  buttonBase:
    "inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-medium transition disabled:cursor-not-allowed disabled:opacity-60",

  buttonPrimary:
    "inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-medium transition disabled:cursor-not-allowed disabled:opacity-60 bg-slate-900 text-white hover:bg-slate-800",

  buttonSecondary:
    "inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-medium transition disabled:cursor-not-allowed disabled:opacity-60 bg-slate-200 text-slate-900 hover:bg-slate-300",

  buttonGhost:
    "inline-flex items-center justify-center rounded-lg px-4 py-2 text-sm font-medium transition disabled:cursor-not-allowed disabled:opacity-60 bg-transparent text-slate-700 hover:bg-slate-100"
} as const
