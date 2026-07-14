<%@ page language="java" contentType="text/html; charset=UTF-8" pageEncoding="UTF-8" %>
<%@ page import="com.travelx.model.Property" %>
<%
    Property p = (Property) request.getAttribute("property");
    if (p == null) { response.sendRedirect(request.getContextPath() + "/ListingsServlet"); return; }
    request.setAttribute("pageTitle", "Reserve " + p.getTitle() + " - TravelX");
    String error = (String) request.getAttribute("error");
%>
<%@ include file="includes/header.jsp" %>

<div class="container mt-4 mb-5">
    <a href="<%= request.getContextPath() %>/ListingDetailsServlet?id=<%= p.getId() %>" class="text-decoration-none text-muted" style="font-size:14px;">&larr; Back to property</a>
    <div class="row mt-3 justify-content-center">
        <div class="col-lg-7">
            <div class="info-box">
                <h2 class="section-title mb-1">Reserve your stay</h2>
                <p class="text-muted mb-4"><strong><%= p.getTitle() %></strong> in <%= p.getCity() %>, <%= p.getCountry() %></p>

                <% if (error != null) { %>
                    <div class="tx-alert" role="alert"><%= error %></div>
                <% } %>

                <form action="<%= request.getContextPath() %>/BookingServlet" method="post" class="row g-3">
                    <input type="hidden" name="propertyId" value="<%= p.getId() %>">
                    <div class="col-md-6">
                        <label for="checkIn" class="form-label fw-semibold">Check-in</label>
                        <input id="checkIn" name="checkIn" type="date" class="form-control" required>
                    </div>
                    <div class="col-md-6">
                        <label for="checkOut" class="form-label fw-semibold">Check-out</label>
                        <input id="checkOut" name="checkOut" type="date" class="form-control" required>
                    </div>
                    <div class="col-md-6">
                        <label for="guests" class="form-label fw-semibold">Guests</label>
                        <input id="guests" name="guests" type="number" class="form-control" min="1" max="<%= p.getMaxGuests() %>" value="1" required>
                        <div class="form-text">Maximum <%= p.getMaxGuests() %> guests.</div>
                    </div>
                    <div class="col-12 mt-4">
                        <div class="d-flex justify-content-between align-items-center border-top pt-3 mb-3">
                            <span class="text-muted">Price per night</span>
                            <strong>&#8377;<%= p.getPricePerNight() %></strong>
                        </div>
                        <button type="submit" class="btn btn-brand w-100">Confirm reservation</button>
                        <p class="text-muted small text-center mt-3 mb-0">This college-project demo confirms the booking without a real payment gateway.</p>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>

<script>
    const today = new Date().toISOString().split('T')[0];
    const checkIn = document.getElementById('checkIn');
    const checkOut = document.getElementById('checkOut');
    checkIn.min = today;
    checkOut.min = today;
    checkIn.addEventListener('change', function () {
        checkOut.min = checkIn.value || today;
        if (checkOut.value && checkOut.value <= checkIn.value) checkOut.value = '';
    });
</script>

<%@ include file="includes/footer.jsp" %>
