package com.travelx.dao;


import com.travelx.model.Property;

import java.math.BigDecimal;
import java.sql.*;
import java.util.ArrayList;
import java.util.List;

public class PropertyDAO {

    private Property map(ResultSet rs) throws SQLException {
        Property p = new Property();
        p.setId(rs.getInt("id"));
        p.setHostId(rs.getInt("host_id"));
        p.setTitle(rs.getString("title"));
        p.setDescription(rs.getString("description"));
        p.setCity(rs.getString("city"));
        p.setCountry(rs.getString("country"));
        p.setPropertyType(rs.getString("property_type"));
        p.setBedrooms(rs.getInt("bedrooms"));
        p.setBathrooms(rs.getInt("bathrooms"));
        p.setMaxGuests(rs.getInt("max_guests"));
        p.setPricePerNight(rs.getBigDecimal("price_per_night"));
        p.setImageUrl(rs.getString("image_url"));
        p.setAmenities(rs.getString("amenities"));
        try { p.setHostName(rs.getString("host_name")); } catch (SQLException ignore) {}
        return p;
    }

    public List<Property> findAll() throws SQLException {
        String sql = "SELECT p.*, u.name AS host_name FROM properties p " +
                     "JOIN users u ON p.host_id = u.id ORDER BY p.created_at DESC";
        List<Property> list = new ArrayList<>();
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql);
             ResultSet rs = ps.executeQuery()) {
            while (rs.next()) list.add(map(rs));
        }
        return list;
    }

    public List<Property> search(String city, BigDecimal maxPrice, Integer guests) throws SQLException {
        StringBuilder sql = new StringBuilder(
            "SELECT p.*, u.name AS host_name FROM properties p " +
            "JOIN users u ON p.host_id = u.id WHERE 1=1 ");
        List<Object> params = new ArrayList<>();
        if (city != null && !city.trim().isEmpty()) {
            sql.append("AND LOWER(p.city) LIKE ? ");
            params.add("%" + city.trim().toLowerCase() + "%");
        }
        if (maxPrice != null) {
            sql.append("AND p.price_per_night <= ? ");
            params.add(maxPrice);
        }
        if (guests != null && guests > 0) {
            sql.append("AND p.max_guests >= ? ");
            params.add(guests);
        }
        sql.append("ORDER BY p.created_at DESC");

        List<Property> list = new ArrayList<>();
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql.toString())) {
            for (int i = 0; i < params.size(); i++) ps.setObject(i + 1, params.get(i));
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) list.add(map(rs));
            }
        }
        return list;
    }

    public Property findById(int id) throws SQLException {
        String sql = "SELECT p.*, u.name AS host_name FROM properties p " +
                     "JOIN users u ON p.host_id = u.id WHERE p.id = ?";
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, id);
            try (ResultSet rs = ps.executeQuery()) {
                if (rs.next()) return map(rs);
            }
        }
        return null;
    }

    public List<Property> findByHost(int hostId) throws SQLException {
        String sql = "SELECT p.*, u.name AS host_name FROM properties p " +
                     "JOIN users u ON p.host_id = u.id WHERE p.host_id = ? ORDER BY p.created_at DESC";
        List<Property> list = new ArrayList<>();
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, hostId);
            try (ResultSet rs = ps.executeQuery()) {
                while (rs.next()) list.add(map(rs));
            }
        }
        return list;
    }

    public int insert(Property p) throws SQLException {
        String sql = "INSERT INTO properties (host_id, title, description, city, country, property_type, " +
                     "bedrooms, bathrooms, max_guests, price_per_night, image_url, amenities) " +
                     "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)";
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS)) {
            ps.setInt(1, p.getHostId());
            ps.setString(2, p.getTitle());
            ps.setString(3, p.getDescription());
            ps.setString(4, p.getCity());
            ps.setString(5, p.getCountry());
            ps.setString(6, p.getPropertyType());
            ps.setInt(7, p.getBedrooms());
            ps.setInt(8, p.getBathrooms());
            ps.setInt(9, p.getMaxGuests());
            ps.setBigDecimal(10, p.getPricePerNight());
            ps.setString(11, p.getImageUrl());
            ps.setString(12, p.getAmenities());
            int rows = ps.executeUpdate();
            if (rows > 0) {
                ResultSet keys = ps.getGeneratedKeys();
                if (keys.next()) return keys.getInt(1);
            }
        }
        return -1;
    }

    public boolean delete(int id, int hostId) throws SQLException {
        String sql = "DELETE FROM properties WHERE id = ? AND host_id = ?";
        try (Connection con = DBConnection.getConnection();
             PreparedStatement ps = con.prepareStatement(sql)) {
            ps.setInt(1, id);
            ps.setInt(2, hostId);
            return ps.executeUpdate() > 0;
        }
    }
}
