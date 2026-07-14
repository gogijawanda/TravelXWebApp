<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<%@ page import="java.util.List, com.travelx.model.Booking" %>
<%
    List<Booking> bookings = (List<Booking>) request.getAttribute("bookings");
    if (bookings == null) bookings = new java.util.ArrayList<>();
    request.setAttribute("pageTitle", "My Bookings - TravelX");
%>
<%@ include file="includes/header.jsp" %>

<div class="container mt-4">
    <h2 class="section-title">My Bookings</h2>

    <% if (request.getParameter("msg") != null) { %>
        <div class="tx-alert success"><%= request.getParameter("msg") %></div>
    <% } %>

    <% if (bookings.isEmpty()) { %>
        <div class="tx-alert info">
            You have no bookings yet. <a href="<%= request.getContextPath() %>/ListingsServlet">Browse stays</a> to make your first trip.
        </div>
    <% } else { %>
        <% for (Booking b : bookings) { %>
            <div class="booking-row">
                <img src="<%= b.getPropertyImage() %>" alt="<%= b.getPropertyTitle() %>">
                <div class="info">
                    <div class="d-flex align-items-center gap-2 mb-1">
                        <strong><%= b.getPropertyTitle() %></strong>
                        <span class="status-pill status-<%= b.getStatus() %>"><%= b.getStatus() %></span>
                    </div>
                    <div class="text-muted small mb-1"><%= b.getPropertyCity() %></div>
                    <div class="small">
                        <%= b.getCheckIn() %> &rarr; <%= b.getCheckOut() %> · <%= b.getGuests() %> guest(s)
                    </div>
                    <div class="fw-bold mt-1">₹<%= b.getTotalPrice() %> <span class="text-muted small fw-normal">· Payment <%= b.getPaymentStatus() %></span></div>
                </div>
                <div>
                    <a href="<%= request.getContextPath() %>/ListingDetailsServlet?id=<%= b.getPropertyId() %>" class="btn btn-outline-secondary btn-sm">View</a>
                    <% if ("CONFIRMED".equals(b.getStatus())) { %>
                        <a href="<%= request.getContextPath() %>/CancelBookingServlet?id=<%= b.getId() %>"
                           onclick="return confirm('Cancel this booking?')"
                           class="btn btn-outline-danger btn-sm">Cancel</a>
                    <% } %>
                </div>
            </div>
        <% } %>
    <% } %>
</div>

<%@ include file="includes/footer.jsp" %>
