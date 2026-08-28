import { create } from "zustand";

interface AuthStore {
  token: string | null;
  setToken: (token: string) => void;
  clearToken: () => void;
}

export const useAuthStore = create<AuthStore>((set) => ({
  token: null,

  setToken: (token) => {
    if (typeof window !== "undefined") {
      localStorage.setItem(
        "facebook-commerce-ai-token",
        token,
      );
    }

    set({ token });
  },

  clearToken: () => {
    if (typeof window !== "undefined") {
      localStorage.removeItem(
        "facebook-commerce-ai-token",
      );
    }

    set({ token: null });
  },
}));
