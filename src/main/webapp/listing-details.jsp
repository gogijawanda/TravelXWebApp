<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<%@ page import="com.travelx.model.Property, com.travelx.model.User" %>
<%
    Property p = (Property) request.getAttribute("property");
    if (p == null) { response.sendRedirect(request.getContextPath() + "/ListingsServlet"); return; }
    User u = (User) session.getAttribute("user");
    request.setAttribute("pageTitle", p.getTitle() + " - TravelX");
%>
<%@ include file="includes/header.jsp" %>

<div class="container mt-4">
    <a href="<%= request.getContextPath() %>/ListingsServlet" class="text-decoration-none text-muted" style="font-size:14px;">&larr; Back to listings</a>
    <h1 class="fw-bold mt-2 mb-1"><%= p.getTitle() %></h1>
    <p class="text-muted"><%= p.getCity() %>, <%= p.getCountry() %> · Hosted by <%= p.getHostName() %></p>

    <img src="<%= p.getImageUrl() %>" alt="<%= p.getTitle() %>" class="detail-hero-img">

    <div class="row">
        <div class="col-lg-8">
            <div class="info-box">
                <h4>About this place</h4>
                <p class="mb-0"><%= p.getDescription() %></p>
            </div>

            <div class="info-box">
                <h4>Overview</h4>
                <div class="row">
                    <div class="col-6 col-md-3"><strong><%= p.getBedrooms() %></strong><br><span class="text-muted">Bedrooms</span></div>
                    <div class="col-6 col-md-3"><strong><%= p.getBathrooms() %></strong><br><span class="text-muted">Bathrooms</span></div>
                    <div class="col-6 col-md-3"><strong><%= p.getMaxGuests() %></strong><br><span class="text-muted">Max guests</span></div>
                    <div class="col-6 col-md-3"><strong><%= p.getPropertyType() %></strong><br><span class="text-muted">Type</span></div>
                </div>
            </div>

            <% if (p.getAmenities() != null && !p.getAmenities().isEmpty()) { %>
                <div class="info-box">
                    <h4>Amenities</h4>
                    <% for (String a : p.getAmenities().split(",")) { %>
                        <span class="amenity-badge"><%= a.trim() %></span>
                    <% } %>
                </div>
            <% } %>
        </div>

        <div class="col-lg-4">
            <div class="booking-box">
                <div class="price mb-3" style="font-size:24px; color: var(--brand-primary); font-weight:800;">
                    ₹<%= p.getPricePerNight() %> <small class="text-muted fw-normal" style="font-size:14px;">/ night</small>
                </div>
                <% if (u == null) { %>
                    <a href="<%= request.getContextPath() %>/login.jsp?msg=Please+login+to+book" class="btn btn-brand w-100">Log in to book</a>
                <% } else if (u.getId() == p.getHostId()) { %>
                    <p class="text-muted small mb-0">This is your listing. You can manage it from <a href="<%= request.getContextPath() %>/MyPropertiesServlet">My Properties</a>.</p>
                <% } else { %>
                    <a href="<%= request.getContextPath() %>/BookingServlet?propertyId=<%= p.getId() %>" class="btn btn-brand w-100">Reserve now</a>
                    <p class="text-muted small mt-3 mb-0">You won't be charged yet.</p>
                <% } %>
            </div>
        </div>
    </div>
</div>

<%@ include file="includes/footer.jsp" %>
