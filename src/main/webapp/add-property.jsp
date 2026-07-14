<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>


<%
request.setAttribute("pageTitle", "List a Property - TravelX");
%>

<%@ include file="includes/header.jsp" %>

<div class="container mt-4">
    <h2 class="section-title">List your property</h2>
    <p class="text-muted mb-4">Fill in the details below to publish your stay on travelX.</p>

    <% if (request.getAttribute("error") != null) { %>
        <div class="tx-alert error"><%= request.getAttribute("error") %></div>
    <% } %>

    <div class="info-box">
        <form action="<%= request.getContextPath() %>/AddPropertyServlet" method="post">
            <div class="row">
                <div class="col-md-8 mb-3">
                    <label class="form-label">Title</label>
                    <input type="text" name="title" class="form-control" required placeholder="e.g. Cozy Riverside Cabin">
                </div>
                <div class="col-md-4 mb-3">
                    <label class="form-label">Property type</label>
                    <select name="propertyType" class="form-select">
                        <option>Apartment</option><option>Villa</option><option>Cabin</option>
                        <option>Loft</option><option>Heritage</option><option>Houseboat</option>
                        <option>Cottage</option><option>Hotel Room</option>
                    </select>
                </div>
            </div>

            <div class="mb-3">
                <label class="form-label">Description</label>
                <textarea name="description" class="form-control" rows="4" required placeholder="Describe your place, view, vibes and what makes it special."></textarea>
            </div>

            <div class="row">
                <div class="col-md-6 mb-3">
                    <label class="form-label">City</label>
                    <input type="text" name="city" class="form-control" required>
                </div>
                <div class="col-md-6 mb-3">
                    <label class="form-label">Country</label>
                    <input type="text" name="country" class="form-control" value="India" required>
                </div>
            </div>

            <div class="row">
                <div class="col-md-3 mb-3">
                    <label class="form-label">Bedrooms</label>
                    <input type="number" name="bedrooms" min="0" value="1" class="form-control">
                </div>
                <div class="col-md-3 mb-3">
                    <label class="form-label">Bathrooms</label>
                    <input type="number" name="bathrooms" min="0" value="1" class="form-control">
                </div>
                <div class="col-md-3 mb-3">
                    <label class="form-label">Max guests</label>
                    <input type="number" name="maxGuests" min="1" value="2" class="form-control">
                </div>
                <div class="col-md-3 mb-3">
                    <label class="form-label">Price / night (₹)</label>
                    <input type="number" name="pricePerNight" step="0.01" min="0" required class="form-control">
                </div>
            </div>

            <div class="mb-3">
                <label class="form-label">Image URL</label>
                <input type="url" name="imageUrl" class="form-control" required
                       placeholder="https://images.unsplash.com/photo-...">
                <small class="text-muted">Tip: use a free image from Unsplash or any hosted image URL.</small>
            </div>

            <div class="mb-3">
                <label class="form-label">Amenities (comma separated)</label>
                <input type="text" name="amenities" class="form-control" placeholder="WiFi, AC, Parking, Kitchen">
            </div>

            <button type="submit" class="btn btn-brand">Publish property</button>
            <a href="<%= request.getContextPath() %>/MyPropertiesServlet" class="btn btn-outline-secondary ms-2">Cancel</a>
        </form>
    </div>
</div>

<%@ include file="includes/footer.jsp" %>