<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<%@ page import="java.util.List, com.travelx.model.Property, com.travelx.dao.PropertyDAO" %>
<%
    List<Property> featured = new java.util.ArrayList<>();
    try {
        List<Property> all = new PropertyDAO().findAll();
        int limit = Math.min(6, all.size());
        for (int i = 0; i < limit; i++) featured.add(all.get(i));
    } catch (Exception e) { /* db may be down - show empty state */ }
    request.setAttribute("pageTitle", "TravelX - Discover Amazing Stays");
%>
<%@ include file="includes/header.jsp" %>

<section class="tx-hero">
    <div class="container">
        <h1>Find your next unforgettable stay</h1>
        <p class="lead">Discover cabins, beach houses, and city lofts hand-picked for travelers who love the unique.</p>

        <div class="tx-search-card">
            <form action="<%= request.getContextPath() %>/SearchServlet" method="get" class="row g-3 align-items-end">
                <div class="col-md-4">
                    <label class="form-label fw-semibold">Where</label>
                    <input type="text" name="city" class="form-control" placeholder="City e.g. Goa, Manali">
                </div>
                <div class="col-md-3">
                    <label class="form-label fw-semibold">Guests</label>
                    <input type="number" name="guests" min="1" class="form-control" placeholder="2">
                </div>
                <div class="col-md-3">
                    <label class="form-label fw-semibold">Max price / night (₹)</label>
                    <input type="number" name="maxPrice" min="0" class="form-control" placeholder="5000">
                </div>
                <div class="col-md-2">
                    <button type="submit" class="btn btn-brand w-100">Search</button>
                </div>
            </form>
        </div>
    </div>
</section>

<section class="container">
    <h2 class="section-title">Featured Stays</h2>
    <% if (featured.isEmpty()) { %>
        <div class="tx-alert info">No properties yet. Run the SQL script and reload — or list your own property!</div>
    <% } else { %>
        <div class="row">
            <% for (Property p : featured) { %>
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
</section>

<section class="container mt-5">
    <h2 class="section-title">Why travelX?</h2>
    <div class="row">
        <div class="col-md-4 mb-3">
            <div class="info-box">
                <h5>Hand-picked stays</h5>
                <p class="text-muted mb-0">Every property is curated for a unique travel experience.</p>
            </div>
        </div>
        <div class="col-md-4 mb-3">
            <div class="info-box">
                <h5>Instant bookings</h5>
                <p class="text-muted mb-0">Reserve in seconds. No back-and-forth. Confirmed instantly.</p>
            </div>
        </div>
        <div class="col-md-4 mb-3">
            <div class="info-box">
                <h5>Become a host</h5>
                <p class="text-muted mb-0">List your place in minutes and earn from your empty room.</p>
            </div>
        </div>
    </div>
</section>

<%@ include file="includes/footer.jsp" %>