import type { ComponentProps } from "react";
import { cn } from "@/lib/utils";

export function Card({ className, ...props }: ComponentProps<"div">) {
  const classes = cn("rounded-lg border border-slate-200 bg-white shadow-sm", className);
  return <div className={classes} {...props} />;
}
