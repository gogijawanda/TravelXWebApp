<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>
<%@ page import="java.util.List, com.travelx.model.Property" %>
<%
    List<Property> properties = (List<Property>) request.getAttribute("properties");
    if (properties == null) {
        try { properties = new com.travelx.dao.PropertyDAO().findAll(); }
        catch (Exception e) { properties = new java.util.ArrayList<>(); }
    }
    String sCity = (String) request.getAttribute("searchCity");
    String sPrice = (String) request.getAttribute("searchPrice");
    String sGuests = (String) request.getAttribute("searchGuests");
    request.setAttribute("pageTitle", "Explore stays - TravelX");
%>
<%@ include file="includes/header.jsp" %>
<div class="container mt-4">
    <h2 class="section-title mb-2">Explore stays</h2>
    <p class="text-muted mb-4"><%= properties.size() %> properties found</p>
    <!-- Filter bar -->
    <div class="tx-search-card mb-4">
        <form action="<%= request.getContextPath() %>/SearchServlet" method="get" class="row g-2 align-items-end">
            <div class="col-md-4">
                <label class="form-label fw-semibold">City</label>
                <input type="text" name="city" class="form-control" value="<%= sCity == null ? "" : sCity %>" placeholder="Any city">
            </div>
            <div class="col-md-3">
                <label class="form-label fw-semibold">Guests</label>
                <input type="number" name="guests" min="1" class="form-control" value="<%= sGuests == null ? "" : sGuests %>">
            </div>
            <div class="col-md-3">
                <label class="form-label fw-semibold">Max price / night</label>
                <input type="number" name="maxPrice" min="0" class="form-control" value="<%= sPrice == null ? "" : sPrice %>">
            </div>
            <div class="col-md-2">
                <button type="submit" class="btn btn-brand w-100">Filter</button>
            </div>
        </form>
    </div>
    <% if (properties.isEmpty()) { %>
        <div class="tx-alert info">No properties match your search. Try a different filter.</div>
    <% } else { %>
        <div class="row">
            <% for (Property p : properties) { %>
                <div class="col-lg-4 col-md-6">
                    <a href="<%= request.getContextPath() %>/ListingDetailsServlet?id=<%= p.getId() %>" class="text-decoration-none text-dark">
                        <div class="property-card">
                            <div class="img-wrap"><img src="<%= p.getImageUrl() %>" alt="<%= p.getTitle() %>"></div>
                            <div class="body">
                                <h5><%= p.getTitle() %></h5>
                                <div class="loc"><%= p.getCity() %>, <%= p.getCountry() %> · <%= p.getPropertyType() %></div>
                                <div class="loc"><%= p.getBedrooms() %> bed · <%= p.getBathrooms() %> bath · up to <%= p.getMaxGuests() %> guests</div>
                                <div class="price">₹<%= p.getPricePerNight() %> <small>/ night</small></div>
                            </div>
                        </div>
                    </a>
                </div>
            <% } %>
        </div>
    <% } %>
</div>
<%@ include file="includes/footer.jsp" %>