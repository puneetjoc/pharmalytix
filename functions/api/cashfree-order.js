export async function onRequestPost({ request, env }) {
  try {
    if (!env.CASHFREE_APP_ID || !env.CASHFREE_SECRET_KEY) {
      return Response.json(
        { error: "Cashfree API credentials are not configured in Cloudflare Pages." },
        { status: 500 }
      );
    }

    const body = await request.json();
    const isSandbox = (env.CASHFREE_ENV || "production").toLowerCase() === "sandbox";
    const baseUrl = isSandbox
      ? "https://sandbox.cashfree.com/pg/orders"
      : "https://api.cashfree.com/pg/orders";

    const cleanTool = String(body.toolId || "pro").replace(/[^a-zA-Z0-9_-]/g, "").slice(0, 16);
    const orderId = `phx_${cleanTool}_${Date.now()}`;
    const phone = String(body.customerPhone || "").replace(/\D/g, "").slice(-10);

    if (phone.length !== 10) {
      return Response.json({ error: "Please enter a valid 10-digit mobile number." }, { status: 400 });
    }

    const cfRes = await fetch(baseUrl, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "x-api-version": "2025-01-01",
        "x-client-id": env.CASHFREE_APP_ID,
        "x-client-secret": env.CASHFREE_SECRET_KEY,
      },
      body: JSON.stringify({
        order_id: orderId,
        order_amount: 9,
        order_currency: "INR",
        order_note: `Pharmalytix Pro unlock: ${cleanTool}`,
        customer_details: {
          customer_id: `cust_${phone}`,
          customer_name: String(body.customerName || "Researcher").slice(0, 80),
          customer_email: String(body.customerEmail || "user@pharmalytix.pages.dev"),
          customer_phone: phone,
        },
      }),
    });

    const data = await cfRes.json();
    if (!cfRes.ok || !data.payment_session_id) {
      return Response.json(
        { error: data.message || "Cashfree order creation failed." },
        { status: cfRes.status || 500 }
      );
    }

    return Response.json({
      order_id: data.order_id,
      payment_session_id: data.payment_session_id,
      mode: isSandbox ? "sandbox" : "production",
    });
  } catch (err) {
    return Response.json({ error: err.message || "Server error" }, { status: 500 });
  }
}
