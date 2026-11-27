import { Card } from "@/components/ui/card";
import { t } from "@/lib/i18n";

export function Home() {
  return (
    <main className="mx-auto max-w-3xl px-6 py-16">
      <Card className="p-6">
        <h1 className="text-3xl font-semibold text-slate-900">{t("appName")}</h1>
      </Card>
    </main>
  );
}
