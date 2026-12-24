import React from "react";
import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, expect, it, vi } from "vitest";

vi.mock("next/navigation", () => ({
  useRouter: () => ({ push: vi.fn() }),
  useSearchParams: () => new URLSearchParams(),
}));
vi.mock("@/context/AuthContext", () => ({ useAuth: () => ({ user: null }) }));
vi.mock("next/script", () => ({ default: () => <span>Google SDK</span> }));

afterEach(() => {
  cleanup();
  vi.unstubAllEnvs();
  vi.resetModules();
});

it.each([["", false], ["  ", false], ["configured", true]] as const)(
  "gates the Google button and SDK for client ID %j",
  async (value, enabled) => {
    vi.stubEnv("NEXT_PUBLIC_GOOGLE_CLIENT_ID", value);
    const { default: Login } = await import("../app/login/page");
    render(<Login />);
    expect(Boolean(screen.queryByText("Continue with Google"))).toBe(enabled);
    expect(Boolean(screen.queryByText("Google SDK"))).toBe(enabled);
  },
);
