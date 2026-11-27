const messages = { appName: "Books" } as const;

export function t(key: keyof typeof messages): string {
  return messages[key];
}
