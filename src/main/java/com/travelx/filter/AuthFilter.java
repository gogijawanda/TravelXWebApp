package com.travelx.filter;


import com.travelx.model.User;

import jakarta.servlet.*;
import jakarta.servlet.annotation.WebFilter;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.servlet.http.HttpSession;

import java.io.IOException;

/**
 * Protects private pages/actions. Any request to a URL that requires a logged-in
 * user is redirected to /login.jsp if no session user is found.
 */
@WebFilter(urlPatterns = {
        "/add-property.jsp",
        "/my-properties.jsp",
        "/my-bookings.jsp",
        "/booking.jsp",
        "/profile.jsp",
        "/AddPropertyServlet",
        "/DeletePropertyServlet",
        "/MyPropertiesServlet",
        "/BookingServlet",
        "/MyBookingsServlet",
        "/CancelBookingServlet",
        "/UpdateProfileServlet"
})
public class AuthFilter implements Filter {

    @Override
    public void doFilter(ServletRequest req, ServletResponse res, FilterChain chain)
            throws IOException, ServletException {
        HttpServletRequest request = (HttpServletRequest) req;
        HttpServletResponse response = (HttpServletResponse) res;
        HttpSession session = request.getSession(false);
        User user = (session != null) ? (User) session.getAttribute("user") : null;
        if (user == null) {
            response.sendRedirect(request.getContextPath() + "/login.jsp?msg=Please+login+to+continue");
            return;
        }
        chain.doFilter(req, res);
    }
}
