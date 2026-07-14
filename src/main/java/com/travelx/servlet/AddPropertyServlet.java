package com.travelx.servlet;

import com.travelx.dao.PropertyDAO;
import com.travelx.model.Property;
import com.travelx.model.User;

import jakarta.servlet.ServletException;
import jakarta.servlet.annotation.WebServlet;
import jakarta.servlet.http.HttpServlet;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

import java.io.IOException;
import java.math.BigDecimal;
import java.sql.SQLException;

@WebServlet("/AddPropertyServlet")
public class AddPropertyServlet extends HttpServlet {

    /**
	 * 
	 */
	private static final long serialVersionUID = 1L;

	@Override
    protected void doPost(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {

        User user = (User) req.getSession().getAttribute("user");

        try {
            Property p = new Property();
            p.setHostId(user.getId());
            p.setTitle(req.getParameter("title"));
            p.setDescription(req.getParameter("description"));
            p.setCity(req.getParameter("city"));
            p.setCountry(req.getParameter("country"));
            p.setPropertyType(req.getParameter("propertyType"));
            p.setBedrooms(parseInt(req.getParameter("bedrooms"), 1));
            p.setBathrooms(parseInt(req.getParameter("bathrooms"), 1));
            p.setMaxGuests(parseInt(req.getParameter("maxGuests"), 2));
            p.setPricePerNight(new BigDecimal(req.getParameter("pricePerNight")));
            p.setImageUrl(req.getParameter("imageUrl"));
            p.setAmenities(req.getParameter("amenities"));

            int id = new PropertyDAO().insert(p);
            if (id > 0) {
                resp.sendRedirect("MyPropertiesServlet?msg=Property+added+successfully");
            } else {
                req.setAttribute("error", "Failed to add property.");
                req.getRequestDispatcher("add-property.jsp").forward(req, resp);
            }
        } catch (SQLException | NumberFormatException e) {
            req.setAttribute("error", "Invalid input: " + e.getMessage());
            req.getRequestDispatcher("add-property.jsp").forward(req, resp);
        }
    }

    private int parseInt(String s, int def) {
        try { return Integer.parseInt(s); } catch (Exception e) { return def; }
    }
}