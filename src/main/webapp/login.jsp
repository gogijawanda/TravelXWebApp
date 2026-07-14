<%@ page language="java" contentType="text/html; charset=UTF-8"
    pageEncoding="UTF-8"%>

<% request.setAttribute("pageTitle", "Login - TravelX"); %>
<%@ include file="includes/header.jsp" %>

<div class="auth-wrap">
    <div class="auth-card">
        <h2>Welcome back</h2>
        <p class="sub">Log in to continue exploring stays on travelX.</p>

        <% if (request.getParameter("msg") != null) { %>
            <div class="tx-alert info"><%= request.getParameter("msg") %></div>
        <% } %>
        <% if (request.getAttribute("error") != null) { %>
            <div class="tx-alert error"><%= request.getAttribute("error") %></div>
        <% } %>

        <form action="<%= request.getContextPath() %>/LoginServlet" method="post">
            <div class="mb-3">
                <label class="form-label">Email</label>
                <input type="email" name="email" class="form-control" required placeholder="you@example.com">
            </div>
            <div class="mb-3">
                <label class="form-label">Password</label>
                <input type="password" name="password" class="form-control" required placeholder="Enter password">
            </div>
            <button type="submit" class="btn btn-brand w-100">Log in</button>
        </form>

        <p class="text-center mt-3 mb-0" style="font-size:14px;">
            No account? <a href="<%= request.getContextPath() %>/signup.jsp">Sign up here</a>
        </p>
        <p class="text-center mt-2 mb-0" style="font-size:12px; color:#94a3b8;">
            Demo: <code>demo@travelx.com</code> / <code>demo123</code>
        </p>
    </div>
</div>

<%@ include file="includes/footer.jsp" %>