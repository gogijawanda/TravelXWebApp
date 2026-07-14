package com.travelx.servlet;

import com.travelx.dao.PropertyDAO;
import com.travelx.model.Property;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.math.BigDecimal;
import java.sql.SQLException;
import java.util.List;

@WebServlet("/SearchServlet")
public class SearchServlet extends HttpServlet {

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        String city = req.getParameter("city");
        String priceStr = req.getParameter("maxPrice");
        String guestsStr = req.getParameter("guests");

        BigDecimal maxPrice = null;
        Integer guests = null;
        try { if (priceStr != null && !priceStr.isEmpty()) maxPrice = new BigDecimal(priceStr); } catch (Exception ignore) {}
        try { if (guestsStr != null && !guestsStr.isEmpty()) guests = Integer.parseInt(guestsStr); } catch (Exception ignore) {}

        try {
            List<Property> results = new PropertyDAO().search(city, maxPrice, guests);
            req.setAttribute("properties", results);
            req.setAttribute("searchCity", city);
            req.setAttribute("searchPrice", priceStr);
            req.setAttribute("searchGuests", guestsStr);
            req.getRequestDispatcher("listing.jsp").forward(req, resp);
        } catch (SQLException e) {
            throw new ServletException(e);
        }
    }

    @Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        doGet(req, resp);
    }
}
