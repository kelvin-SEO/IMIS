export const hasAccess = (role: string, required: string) =>
  role === required || role === "admin";
