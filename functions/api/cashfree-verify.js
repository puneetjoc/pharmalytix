export async function onRequestGet({ request, env }) {
  try {
    if (!env.CASHFREE_APP_ID || !env.CASHFREE_SECRET_KEY) {
      return Response.json(
        { paid: false, error: "Cashfree API credentials are not configured." },
        { status: 500 }
      );
    }

    const url = new URL(request.url);
    const orderId = (url.searchParams.get("order_id") || "").trim();
    if (!orderId || !/^[a-zA-Z0-9_-]{3,45}$/.test(orderId)) {
      return Response.json({ paid: false, error: "Invalid order_id" }, { status: 400 });
    }

    const isSandbox = (env.CASHFREE_ENV || "production").toLowerCase() === "sandbox";
    const baseUrl = isSandbox
      ? "https://sandbox.cashfree.com/pg/orders"
      : "https://api.cashfree.com/pg/orders";

    const cfRes = await fetch(`${baseUrl}/${encodeURIComponent(orderId)}`, {
      method: "GET",
      headers: {
        "x-api-version": "2025-01-01",
        "x-client-id": env.CASHFREE_APP_ID,
        "x-client-secret": env.CASHFREE_SECRET_KEY,
      },
    });

    const data = await cfRes.json();
    const paid = cfRes.ok && data.order_status === "PAID" && Number(data.order_amount) >= 9;

    return Response.json({
      paid,
      order_status: data.order_status || "UNKNOWN",
    });
  } catch (err) {
    return Response.json({ paid: false, error: err.message || "Verification error" }, { status: 500 });
  }
}
