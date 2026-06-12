package com.example.pos.model;

import jakarta.persistence.*;

@Entity
@Table(name = "order_items")
public class OrderItem {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne
    @JoinColumn(name = "order_id")
    private OrderEntity order;

    private Long productId;
    private Integer quantity;
    private Integer unitPriceCents;

    public OrderItem() {}
    public OrderItem(Long productId, Integer quantity, Integer unitPriceCents) {
        this.productId = productId;
        this.quantity = quantity;
        this.unitPriceCents = unitPriceCents;
    }

    public Long getId() { return id; }
    public OrderEntity getOrder() { return order; }
    public void setOrder(OrderEntity order) { this.order = order; }
    public Long getProductId() { return productId; }
    public Integer getQuantity() { return quantity; }
    public Integer getUnitPriceCents() { return unitPriceCents; }
}
